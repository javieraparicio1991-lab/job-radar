from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app import db
from app.scraper import scrape_job_url

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Job Radar", version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    db.init_db()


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


class ScrapeRequest(BaseModel):
    url: str


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/stats")
def stats() -> dict[str, Any]:
    return db.get_stats()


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


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
