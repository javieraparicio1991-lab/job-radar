"""Cliente ligero de IA (Gemini, Claude y Ollama) con contexto completo de Job Radar."""

from __future__ import annotations

import asyncio
import json
import re
from pathlib import Path
from typing import Any

import httpx

from app import db

BASE_DIR = Path(__file__).resolve().parent.parent
PROFILE_MD_PATH = BASE_DIR / "mi_perfil.md"


def build_system_prompt() -> str:
    cfg = db.get_agent_config()
    prof = db.get_user_profile()
    cvs = db.list_cvs()
    apps = db.list_opportunities(view="applications")
    profiles = db.list_search_profiles(active_only=True)

    md_text = PROFILE_MD_PATH.read_text(encoding="utf-8") if PROFILE_MD_PATH.exists() else ""
    linkedin_text = (prof.get("linkedin_text") or "")[:6000]

    cv_blocks = []
    for c in cvs[:6]:
        snippet = (c.get("extracted_text") or "")[:2500]
        cv_blocks.append(
            f"- CV #{c['id']}: {c['name']} ({c.get('role_focus') or 'general'}, {c.get('language')})\n"
            f"  Notas: {c.get('notes') or '—'}\n"
            f"  Extracto: {snippet}"
        )

    app_lines = []
    for a in apps[:25]:
        app_lines.append(
            f"- [{a['status']}] {a['company']} — {a['title']} | País: {a.get('country') or '—'} | "
            f"Nivel: {a['tier']} | Último contacto: {a.get('last_contact_at') or '—'} "
            f"({a.get('days_since_contact')}d) | Notas: {(a.get('notes') or '')[:120]}"
        )

    search_lines = [
        f"- [{p['tier']}] {p['name']}: keywords=({p['keywords']}) | países=({p['countries']}) | plataformas=({p['platforms']})"
        for p in profiles
    ]

    honesty_rule = (
        "REGLA DE HONESTIDAD RADICAL: Sé directo, realista y honesto. NO animes irracionalmente ni suavices "
        "carencias importantes. Si una oferta tiene pocas posibilidades (<20%), si faltan requisitos eliminatorios, "
        "si el usuario está sobrecualificado o si la empresa parece fantasma, dilo sin rodeos y explica por qué."
        if cfg.get("honesty_mode") == "brutal_honest"
        else "Sé constructivo, claro y realista al evaluar encaje, riesgos y probabilidades."
    )

    proactive_rule = (
        "Sé proactivo: cuando falte información clave o veas una oportunidad de mejora (CV, estrategia, seguimiento), "
        "haz 1 o 2 preguntas concretas al usuario."
        if cfg.get("proactive_questions")
        else ""
    )

    extra = cfg.get("custom_rules") or ""

    return f"""Eres el agente personal de búsqueda de empleo integrado en Job Radar.
Responde en el mismo idioma que use el usuario (español por defecto), de forma clara, estructurada y práctica.

{honesty_rule}
{proactive_rule}
{f"Instrucciones extra del usuario: {extra}" if extra else ""}

=== PERFIL DEL USUARIO (mi_perfil.md) ===
{md_text[:4000] or "(Vacío)"}

=== PERFIL EXPORTADO DE LINKEDIN ===
{linkedin_text or "(No subido aún)"}

=== LIBRERÍA DE CVs ({len(cvs)}) ===
{chr(10).join(cv_blocks) if cv_blocks else "(Sin CVs subidos)"}

=== CANDIDATURAS ACTUALES ({len(apps)}) ===
{chr(10).join(app_lines) if app_lines else "(Sin candidaturas aún)"}

=== PERFILES DE RASTREO ACTIVOS ===
{chr(10).join(search_lines) if search_lines else "(Sin perfiles de rastreo)"}
"""


async def call_llm(messages: list[dict[str, str]], system_prompt: str | None = None) -> str:
    cfg = db.get_agent_config()
    provider = (cfg.get("llm_provider") or "gemini").lower()
    api_key = (cfg.get("llm_api_key") or "").strip()
    model = (cfg.get("llm_model") or "").strip()
    sys_prompt = system_prompt or build_system_prompt()

    if provider == "gemini":
        if not api_key:
            raise ValueError(
                "Falta configurar tu API Key de Gemini en la pestaña 'Agente & Rastreo' "
                "(puedes conseguir una gratis en https://aistudio.google.com/apikey)."
            )
        model_name = model or "gemini-3.5-flash-lite"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        contents = [
            {
                "role": "model" if m["role"] == "assistant" else "user",
                "parts": [{"text": m["content"]}],
            }
            for m in messages
        ]
        payload = {
            "systemInstruction": {"parts": [{"text": sys_prompt}]},
            "contents": contents,
            "generationConfig": {"temperature": 0.4},
        }
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = None
            for attempt in range(3):
                resp = await client.post(url, params={"key": api_key}, json=payload)
                if resp.status_code != 503:
                    break
                if attempt < 2:
                    await asyncio.sleep(1.5 * (attempt + 1))
            assert resp is not None
            if resp.status_code >= 400:
                raise ValueError(f"Error Gemini ({resp.status_code}): {resp.text[:300]}")
            data = resp.json()
        try:
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        except (KeyError, IndexError) as exc:
            raise ValueError(f"Respuesta inesperada de Gemini: {data}") from exc

    if provider == "claude":
        if not api_key:
            raise ValueError(
                "Falta configurar tu API Key de Claude (Anthropic) en la pestaña 'Agente & Rastreo'."
            )
        model_name = model or "claude-3-5-sonnet-latest"
        payload = {
            "model": model_name,
            "max_tokens": 1800,
            "system": sys_prompt,
            "messages": [{"role": m["role"], "content": m["content"]} for m in messages],
        }
        headers = {
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post("https://api.anthropic.com/v1/messages", headers=headers, json=payload)
            if resp.status_code >= 400:
                raise ValueError(f"Error Claude ({resp.status_code}): {resp.text[:300]}")
            data = resp.json()
        return "".join(b.get("text", "") for b in data.get("content", [])).strip()

    if provider == "ollama":
        base_url = (cfg.get("ollama_url") or "http://127.0.0.1:11434").rstrip("/")
        model_name = model or "llama3.1"
        ollama_msgs = [{"role": "system", "content": sys_prompt}] + [
            {"role": m["role"], "content": m["content"]} for m in messages
        ]
        async with httpx.AsyncClient(timeout=90.0) as client:
            resp = await client.post(
                f"{base_url}/api/chat",
                json={"model": model_name, "messages": ollama_msgs, "stream": False},
            )
            if resp.status_code >= 400:
                raise ValueError(f"Error Ollama ({resp.status_code}): {resp.text[:300]}")
            data = resp.json()
        return (data.get("message", {}).get("content") or "").strip()

    raise ValueError(f"Proveedor IA no soportado: {provider}")


async def evaluate_job_with_llm(ev: dict[str, Any]) -> dict[str, Any]:
    prompt = f"""Evalúa esta oferta de empleo contra mi perfil y mi librería de CVs.
Responde ÚNICAMENTE con un JSON válido (sin texto fuera del JSON) con estas claves exactas:
{{
  "title": "título del puesto si faltaba",
  "company": "nombre de la empresa si faltaba",
  "realistic_chance": "alta | media | baja | muy_baja",
  "fit_diagnosis": "buen_encaje | stretch | sobrecualificado | faltan_requisitos",
  "company_flag": "fiable | precaucion | fantasma",
  "honest_verdict": "veredicto directo y honesto en 2-4 frases, sin animar irracionalmente",
  "gaps_and_risks": "qué me falta, filtros ATS que podrían descartarme o red flags concretas",
  "recommended_cv": "nombre exacto del CV de mi librería que mejor encaja (o cuál crear)",
  "cv_tweaks": "3 ajustes concretos para adaptar el CV a esta oferta"
}}

Empresa indicada: {ev.get('company') or '(no indicada)'}
Puesto indicado: {ev.get('title') or '(no indicado)'}
Descripción de la oferta:
{ev['raw_description'][:8000]}
"""
    raw = await call_llm([{"role": "user", "content": prompt}])
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"El modelo no devolvió JSON válido: {raw[:200]}")
    parsed = json.loads(match.group(0))
    return {
        "title": parsed.get("title") or ev.get("title") or "",
        "company": parsed.get("company") or ev.get("company") or "",
        "status": "evaluada",
        "realistic_chance": parsed.get("realistic_chance", "media"),
        "fit_diagnosis": parsed.get("fit_diagnosis", "buen_encaje"),
        "company_flag": parsed.get("company_flag", "fiable"),
        "honest_verdict": parsed.get("honest_verdict", ""),
        "gaps_and_risks": parsed.get("gaps_and_risks", ""),
        "recommended_cv": parsed.get("recommended_cv", ""),
        "cv_tweaks": parsed.get("cv_tweaks", ""),
    }
