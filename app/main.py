from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, Query, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app import db
from app.documents import extract_text_from_file
from app.llm import call_llm, evaluate_job_with_llm
from app.scraper import scrape_job_url

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"
PROFILE_MD_PATH = BASE_DIR / "mi_perfil.md"
PROFILE_EXAMPLE_PATH = BASE_DIR / "mi_perfil.example.md"
UPLOADS_DIR = db.DATA_DIR / "uploads"
CVS_DIR = db.DATA_DIR / "cvs"

app = FastAPI(title="Job Radar", version="0.4.0")


@app.on_event("startup")
def on_startup() -> None:
    db.init_db()
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    CVS_DIR.mkdir(parents=True, exist_ok=True)


def _safe_filename(name: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9._-]+", "_", Path(name).name)
    return clean or "document.pdf"


class OpportunityCreate(BaseModel):
    title: str = Field(..., min_length=1)
    company: str = Field(..., min_length=1)
    country: str = ""
    channel: str = "LinkedIn"
    url: str = ""
    tier: str = "intermedio"
    status: str = "pendiente"
    salary_range: str = ""
    interest_score: int = Field(3, ge=1, le=5)
    company_score: int = Field(3, ge=1, le=5)
    company_flag: str = "fiable"
    fit_score: int = Field(3, ge=1, le=5)
    fit_diagnosis: str = "buen_encaje"
    ai_summary: str = ""
    notes: str = ""
    applied_at: str = ""
    last_contact_at: str = ""


class OpportunityUpdate(BaseModel):
    title: str | None = None
    company: str | None = None
    country: str | None = None
    channel: str | None = None
    url: str | None = None
    tier: str | None = None
    status: str | None = None
    salary_range: str | None = None
    interest_score: int | None = Field(None, ge=1, le=5)
    company_score: int | None = Field(None, ge=1, le=5)
    company_flag: str | None = None
    fit_score: int | None = Field(None, ge=1, le=5)
    fit_diagnosis: str | None = None
    ai_summary: str | None = None
    notes: str | None = None
    applied_at: str | None = None
    last_contact_at: str | None = None


class SearchProfileCreate(BaseModel):
    name: str = Field(..., min_length=1)
    tier: str = "intermedio"
    keywords: str = ""
    countries: str = ""
    platforms: str = "LinkedIn"
    notes: str = ""
    active: bool = True


class SearchProfileUpdate(BaseModel):
    name: str | None = None
    tier: str | None = None
    keywords: str | None = None
    countries: str | None = None
    platforms: str | None = None
    notes: str | None = None
    active: bool | None = None


class AgentConfigUpdate(BaseModel):
    frequency: str | None = None
    check_gmail: bool | None = None
    check_platforms: bool | None = None
    honesty_mode: str | None = None
    proactive_questions: bool | None = None
    custom_rules: str | None = None
    llm_provider: str | None = None
    llm_model: str | None = None
    llm_api_key: str | None = None
    ollama_url: str | None = None


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


class ProfileMarkdownUpdate(BaseModel):
    markdown: str


class EvaluationCreate(BaseModel):
    title: str = ""
    company: str = ""
    url: str = ""
    raw_description: str = Field(..., min_length=10)


class EvaluationUpdate(BaseModel):
    title: str | None = None
    company: str | None = None
    url: str | None = None
    status: str | None = None
    realistic_chance: str | None = None
    fit_diagnosis: str | None = None
    company_flag: str | None = None
    honest_verdict: str | None = None
    gaps_and_risks: str | None = None
    recommended_cv: str | None = None
    cv_tweaks: str | None = None


class ScrapeRequest(BaseModel):
    url: str


@app.middleware("http")
async def disable_cache(request, call_next):
    response = await call_next(request)
    if request.url.path == "/" or request.url.path.startswith("/static/"):
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    return response


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": "0.5.0"}


@app.get("/api/stats")
def stats() -> dict[str, Any]:
    return db.get_stats()


# --- Opportunities ---


@app.get("/api/opportunities")
def get_opportunities(
    view: str | None = Query(None, pattern="^(applications|recommendations)$"),
    status: str | None = None,
    tier: str | None = None,
    country: str | None = None,
    search: str | None = None,
) -> list[dict[str, Any]]:
    return db.list_opportunities(
        view=view, status=status, tier=tier, country=country, search=search
    )


@app.post("/api/opportunities", status_code=201)
def create_opportunity(payload: OpportunityCreate) -> dict[str, Any]:
    try:
        return db.create_opportunity(payload.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.patch("/api/opportunities/{opp_id}")
def patch_opportunity(opp_id: int, payload: OpportunityUpdate) -> dict[str, Any]:
    try:
        updated = db.update_opportunity(opp_id, payload.model_dump(exclude_unset=True))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not updated:
        raise HTTPException(status_code=404, detail="Oportunidad no encontrada")
    return updated


@app.delete("/api/opportunities/{opp_id}")
def delete_opportunity(opp_id: int) -> dict[str, bool]:
    if not db.delete_opportunity(opp_id):
        raise HTTPException(status_code=404, detail="Oportunidad no encontrada")
    return {"deleted": True}


@app.post("/api/scrape")
async def scrape_url(payload: ScrapeRequest) -> dict[str, Any]:
    try:
        return await scrape_job_url(payload.url)
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"No se pudo extraer la oferta automáticamente ({exc}). Puedes rellenarla manualmente.",
        ) from exc


# --- Search Profiles ---


@app.get("/api/search-profiles")
def get_search_profiles() -> list[dict[str, Any]]:
    return db.list_search_profiles()


@app.post("/api/search-profiles", status_code=201)
def create_search_profile(payload: SearchProfileCreate) -> dict[str, Any]:
    try:
        return db.create_search_profile(payload.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.patch("/api/search-profiles/{profile_id}")
def patch_search_profile(profile_id: int, payload: SearchProfileUpdate) -> dict[str, Any]:
    updated = db.update_search_profile(profile_id, payload.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Perfil de rastreo no encontrado")
    return updated


@app.delete("/api/search-profiles/{profile_id}")
def delete_search_profile(profile_id: int) -> dict[str, bool]:
    if not db.delete_search_profile(profile_id):
        raise HTTPException(status_code=404, detail="Perfil de rastreo no encontrado")
    return {"deleted": True}


# --- Agent Config ---


def _public_agent_config(cfg: dict[str, Any]) -> dict[str, Any]:
    out = dict(cfg)
    raw_key = out.pop("llm_api_key", "") or ""
    out["has_api_key"] = bool(raw_key.strip())
    return out


@app.get("/api/agent-config")
def get_agent_config() -> dict[str, Any]:
    return _public_agent_config(db.get_agent_config())


@app.put("/api/agent-config")
def put_agent_config(payload: AgentConfigUpdate) -> dict[str, Any]:
    data = payload.model_dump(exclude_unset=True)
    # No sobrescribir la API key con vacío si el usuario no la tocó
    if "llm_api_key" in data and not (data["llm_api_key"] or "").strip():
        data.pop("llm_api_key")
    return _public_agent_config(db.update_agent_config(data))


# --- User Profile & LinkedIn PDF ---


@app.get("/api/profile")
def get_profile() -> dict[str, Any]:
    prof = db.get_user_profile()
    if PROFILE_MD_PATH.exists():
        md = PROFILE_MD_PATH.read_text(encoding="utf-8")
    elif PROFILE_EXAMPLE_PATH.exists():
        md = PROFILE_EXAMPLE_PATH.read_text(encoding="utf-8")
    else:
        md = ""
    return {
        "markdown": md,
        "linkedin_filename": prof["linkedin_filename"],
        "linkedin_text": prof["linkedin_text"],
        "linkedin_chars": len(prof["linkedin_text"] or ""),
        "updated_at": prof["updated_at"],
    }


@app.put("/api/profile")
def put_profile(payload: ProfileMarkdownUpdate) -> dict[str, Any]:
    PROFILE_MD_PATH.write_text(payload.markdown, encoding="utf-8")
    return get_profile()


@app.post("/api/profile/linkedin-pdf")
async def upload_linkedin_pdf(file: UploadFile = File(...)) -> dict[str, Any]:
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Sube un archivo PDF exportado de LinkedIn.")
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = _safe_filename(file.filename)
    dest = UPLOADS_DIR / f"linkedin_{safe_name}"
    dest.write_bytes(await file.read())
    try:
        extracted = extract_text_from_file(dest)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"No se pudo leer el PDF: {exc}") from exc
    db.save_linkedin_profile(safe_name, extracted)
    return get_profile()


# --- CV Library ---


@app.get("/api/cvs")
def list_cvs() -> list[dict[str, Any]]:
    cvs = db.list_cvs()
    return [
        {
            "id": c["id"],
            "name": c["name"],
            "role_focus": c["role_focus"],
            "language": c["language"],
            "filename": c["filename"],
            "notes": c["notes"],
            "chars": len(c.get("extracted_text") or ""),
            "created_at": c["created_at"],
        }
        for c in cvs
    ]


@app.post("/api/cvs", status_code=201)
async def upload_cv(
    file: UploadFile = File(...),
    name: str = Form(...),
    role_focus: str = Form(""),
    language: str = Form("EN"),
    notes: str = Form(""),
) -> dict[str, Any]:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Falta el archivo de CV.")
    ext = Path(file.filename).suffix.lower()
    if ext not in {".pdf", ".txt", ".md"}:
        raise HTTPException(status_code=400, detail="Formatos soportados: PDF, TXT o MD.")
    CVS_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = _safe_filename(file.filename)
    dest = CVS_DIR / f"{db.now_iso().replace(':', '-')}_{safe_name}"
    dest.write_bytes(await file.read())
    try:
        extracted = extract_text_from_file(dest)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Error leyendo el archivo: {exc}") from exc
    return db.create_cv(
        {
            "name": name,
            "role_focus": role_focus,
            "language": language,
            "filename": safe_name,
            "file_path": str(dest),
            "extracted_text": extracted,
            "notes": notes,
        }
    )


@app.get("/api/cvs/{cv_id}/download")
def download_cv(cv_id: int) -> FileResponse:
    cv = db.get_cv(cv_id)
    if not cv or not Path(cv["file_path"]).exists():
        raise HTTPException(status_code=404, detail="CV no encontrado")
    return FileResponse(cv["file_path"], filename=cv["filename"])


@app.delete("/api/cvs/{cv_id}")
def delete_cv(cv_id: int) -> dict[str, bool]:
    deleted = db.delete_cv(cv_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="CV no encontrado")
    p = Path(deleted["file_path"])
    if p.exists():
        p.unlink(missing_ok=True)
    return {"deleted": True}


# --- Job Evaluations (Evaluador honesto de descripciones pegadas) ---


@app.get("/api/evaluations")
def list_evaluations() -> list[dict[str, Any]]:
    return db.list_evaluations()


@app.post("/api/evaluations", status_code=201)
def create_evaluation(payload: EvaluationCreate) -> dict[str, Any]:
    return db.create_evaluation(payload.model_dump())


@app.patch("/api/evaluations/{eval_id}")
def patch_evaluation(eval_id: int, payload: EvaluationUpdate) -> dict[str, Any]:
    updated = db.update_evaluation(eval_id, payload.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    return updated


@app.delete("/api/evaluations/{eval_id}")
def delete_evaluation(eval_id: int) -> dict[str, bool]:
    if not db.delete_evaluation(eval_id):
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    return {"deleted": True}


@app.post("/api/evaluations/{eval_id}/run")
async def run_evaluation(eval_id: int) -> dict[str, Any]:
    ev = db.get_evaluation(eval_id)
    if not ev:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")
    try:
        verdict = await evaluate_job_with_llm(ev)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return db.update_evaluation(eval_id, verdict)  # type: ignore[return-value]


# --- Chat Agente ---


@app.get("/api/chat")
def get_chat() -> list[dict[str, Any]]:
    return db.list_chat_messages()


@app.post("/api/chat")
async def post_chat(payload: ChatRequest) -> dict[str, Any]:
    user_msg = db.add_chat_message("user", payload.message.strip())
    history = db.list_chat_messages(limit=24)
    try:
        reply_text = await call_llm(
            [{"role": m["role"], "content": m["content"]} for m in history]
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    assistant_msg = db.add_chat_message("assistant", reply_text)
    return {"user": user_msg, "assistant": assistant_msg}


@app.delete("/api/chat")
def delete_chat() -> dict[str, bool]:
    db.clear_chat_messages()
    return {"cleared": True}


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
