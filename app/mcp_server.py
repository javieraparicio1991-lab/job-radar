"""Servidor MCP local para conectar Job Radar con agentes de IA (Claude, Gemini, etc.)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

try:
    from mcp.server.mcpserver import MCPServer
except ImportError:  # Compatibilidad con mcp<2
    from mcp.server.fastmcp import FastMCP as MCPServer

from app import db
from app.scraper import scrape_job_url

BASE_DIR = Path(__file__).resolve().parent.parent
PROFILE_PATH = BASE_DIR / "mi_perfil.md"
EXAMPLE_PROFILE_PATH = BASE_DIR / "mi_perfil.example.md"

mcp = MCPServer("job-radar")


@mcp.tool()
def leer_mi_perfil() -> str:
    """Lee el perfil profesional local (mi_perfil.md) y el PDF de LinkedIn subido si existe."""
    db.init_db()
    parts: list[str] = []
    if PROFILE_PATH.exists():
        parts.append("## mi_perfil.md\n" + PROFILE_PATH.read_text(encoding="utf-8"))
    elif EXAMPLE_PROFILE_PATH.exists():
        parts.append(
            "## mi_perfil.example.md (plantilla)\n"
            + EXAMPLE_PROFILE_PATH.read_text(encoding="utf-8")
        )
    prof = db.get_user_profile()
    if prof.get("linkedin_text"):
        parts.append(
            f"## Perfil exportado de LinkedIn ({prof.get('linkedin_filename')})\n"
            + prof["linkedin_text"]
        )
    return "\n\n".join(parts) if parts else "No hay perfil cargado aún."


@mcp.tool()
def obtener_config_agente() -> dict[str, Any]:
    """Devuelve la configuración del agente: frecuencia, chequeo de Gmail/plataformas, modo honestidad."""
    db.init_db()
    return db.get_agent_config()


@mcp.tool()
def listar_cvs() -> list[dict[str, Any]]:
    """Lista las variantes de CV disponibles en la librería del usuario."""
    db.init_db()
    return [
        {
            "id": c["id"],
            "name": c["name"],
            "role_focus": c["role_focus"],
            "language": c["language"],
            "filename": c["filename"],
            "notes": c["notes"],
        }
        for c in db.list_cvs()
    ]


@mcp.tool()
def leer_cv(cv_id: int) -> dict[str, Any]:
    """Lee el texto completo extraído de una variante de CV concreta para evaluarla o adaptarla."""
    db.init_db()
    cv = db.get_cv(cv_id)
    if not cv:
        raise ValueError(f"No existe el CV con id={cv_id}")
    return cv


@mcp.tool()
def listar_evaluaciones_pendientes() -> list[dict[str, Any]]:
    """Devuelve las descripciones de ofertas que el usuario ha pegado para recibir un veredicto honesto."""
    db.init_db()
    return [e for e in db.list_evaluations() if e["status"] == "pendiente_ia"]


@mcp.tool()
def guardar_veredicto_evaluacion(
    eval_id: int,
    title: str = "",
    company: str = "",
    realistic_chance: str = "media",
    fit_diagnosis: str = "buen_encaje",
    company_flag: str = "fiable",
    honest_verdict: str = "",
    gaps_and_risks: str = "",
    recommended_cv: str = "",
    cv_tweaks: str = "",
) -> dict[str, Any]:
    """Guarda el veredicto honesto (sin animar irracionalmente) para una oferta pegada por el usuario.

    - realistic_chance: 'alta', 'media', 'baja', 'muy_baja'
    - fit_diagnosis: 'buen_encaje', 'stretch', 'sobrecualificado', 'faltan_requisitos'
    - company_flag: 'fiable', 'precaucion', 'fantasma'
    """
    db.init_db()
    updated = db.update_evaluation(
        eval_id,
        {
            "title": title or None,
            "company": company or None,
            "status": "evaluada",
            "realistic_chance": realistic_chance,
            "fit_diagnosis": fit_diagnosis,
            "company_flag": company_flag,
            "honest_verdict": honest_verdict,
            "gaps_and_risks": gaps_and_risks,
            "recommended_cv": recommended_cv,
            "cv_tweaks": cv_tweaks,
        },
    )
    if not updated:
        raise ValueError(f"No existe la evaluación con id={eval_id}")
    return updated


@mcp.tool()
def listar_perfiles_rastreo(solo_activos: bool = True) -> list[dict[str, Any]]:
    """Devuelve los perfiles de rastreo configurados (palabras clave, países, plataformas y nivel)."""
    db.init_db()
    return db.list_search_profiles(active_only=solo_activos)


@mcp.tool()
def listar_candidaturas(
    estado: str | None = None,
    nivel: str | None = None,
    pais: str | None = None,
) -> list[dict[str, Any]]:
    """Lista las candidaturas enviadas con sus valoraciones y días desde el último contacto."""
    db.init_db()
    return db.list_opportunities(
        view="applications", status=estado, tier=nivel, country=pais
    )


@mcp.tool()
def listar_recomendaciones(
    nivel: str | None = None,
    pais: str | None = None,
) -> list[dict[str, Any]]:
    """Lista las ofertas pendientes en el buzón de recomendaciones IA."""
    db.init_db()
    return db.list_opportunities(view="recommendations", tier=nivel, country=pais)


@mcp.tool()
def ver_estadisticas() -> dict[str, Any]:
    """Devuelve un resumen rápido: enviadas, pendientes, tasa de respuesta y alertas >14 días."""
    db.init_db()
    return db.get_stats()


@mcp.tool()
async def extraer_oferta_url(url: str) -> dict[str, Any]:
    """Hace un scraping ligero de una URL de oferta para leer título, empresa y texto básico."""
    return await scrape_job_url(url)


@mcp.tool()
def guardar_recomendacion(
    title: str,
    company: str,
    country: str = "",
    channel: str = "LinkedIn",
    url: str = "",
    tier: str = "intermedio",
    salary_range: str = "",
    interest_score: int = 3,
    company_score: int = 3,
    company_flag: str = "fiable",
    fit_score: int = 3,
    fit_diagnosis: str = "buen_encaje",
    ai_summary: str = "",
) -> dict[str, Any]:
    """Guarda una nueva oferta recomendada en el buzón IA con semáforo de empresa y encaje."""
    db.init_db()
    return db.create_opportunity(
        {
            "title": title,
            "company": company,
            "country": country,
            "channel": channel,
            "url": url,
            "tier": tier,
            "status": "recomendada",
            "salary_range": salary_range,
            "interest_score": interest_score,
            "company_score": company_score,
            "company_flag": company_flag,
            "fit_score": fit_score,
            "fit_diagnosis": fit_diagnosis,
            "ai_summary": ai_summary,
        }
    )


@mcp.tool()
def registrar_candidatura(
    title: str,
    company: str,
    country: str = "",
    channel: str = "LinkedIn",
    url: str = "",
    tier: str = "intermedio",
    salary_range: str = "",
    interest_score: int = 4,
    company_score: int = 4,
    company_flag: str = "fiable",
    fit_score: int = 4,
    fit_diagnosis: str = "buen_encaje",
    ai_summary: str = "",
    notes: str = "",
) -> dict[str, Any]:
    """Registra directamente una candidatura ya enviada."""
    db.init_db()
    return db.create_opportunity(
        {
            "title": title,
            "company": company,
            "country": country,
            "channel": channel,
            "url": url,
            "tier": tier,
            "status": "pendiente",
            "salary_range": salary_range,
            "interest_score": interest_score,
            "company_score": company_score,
            "company_flag": company_flag,
            "fit_score": fit_score,
            "fit_diagnosis": fit_diagnosis,
            "ai_summary": ai_summary,
            "notes": notes,
        }
    )


@mcp.tool()
def actualizar_candidatura(
    opp_id: int,
    status: str | None = None,
    last_contact_at: str | None = None,
    notes: str | None = None,
    ai_summary: str | None = None,
    company_flag: str | None = None,
    fit_diagnosis: str | None = None,
) -> dict[str, Any]:
    """Actualiza el estado, fecha del último email o diagnóstico de una candidatura existente."""
    db.init_db()
    updated = db.update_opportunity(
        opp_id,
        {
            "status": status,
            "last_contact_at": last_contact_at,
            "notes": notes,
            "ai_summary": ai_summary,
            "company_flag": company_flag,
            "fit_diagnosis": fit_diagnosis,
        },
    )
    if not updated:
        raise ValueError(f"No existe la candidatura con id={opp_id}")
    return updated


if __name__ == "__main__":
    db.init_db()
    mcp.run()
