from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("JOB_RADAR_DATA_DIR", BASE_DIR / "data"))
DB_PATH = Path(os.environ.get("JOB_RADAR_DB_PATH", DATA_DIR / "job_radar.db"))

VALID_TIERS = {"ambicioso", "intermedio", "puente"}
VALID_STATUSES = {
    "recomendada",
    "pendiente",
    "respondida",
    "entrevista",
    "oferta",
    "rechazada",
    "ghosting",
    "descartada",
}
VALID_COMPANY_FLAGS = {"fiable", "precaucion", "fantasma"}
VALID_FIT_DIAGNOSES = {
    "buen_encaje",
    "sobrecualificado",
    "faltan_requisitos",
    "stretch",
}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def today_iso() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS opportunities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                country TEXT DEFAULT '',
                channel TEXT DEFAULT 'LinkedIn',
                url TEXT DEFAULT '',
                tier TEXT NOT NULL DEFAULT 'intermedio',
                status TEXT NOT NULL DEFAULT 'pendiente',
                salary_range TEXT DEFAULT '',
                interest_score INTEGER DEFAULT 3,
                company_score INTEGER DEFAULT 3,
                company_flag TEXT DEFAULT 'fiable',
                fit_score INTEGER DEFAULT 3,
                fit_diagnosis TEXT DEFAULT 'buen_encaje',
                ai_summary TEXT DEFAULT '',
                notes TEXT DEFAULT '',
                applied_at TEXT DEFAULT '',
                last_contact_at TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS search_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                tier TEXT NOT NULL DEFAULT 'intermedio',
                keywords TEXT NOT NULL DEFAULT '',
                countries TEXT NOT NULL DEFAULT '',
                platforms TEXT NOT NULL DEFAULT 'LinkedIn',
                notes TEXT DEFAULT '',
                active INTEGER NOT NULL DEFAULT 1,
                last_run_at TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS agent_config (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                frequency TEXT NOT NULL DEFAULT 'daily',
                check_gmail INTEGER NOT NULL DEFAULT 1,
                check_platforms INTEGER NOT NULL DEFAULT 1,
                honesty_mode TEXT NOT NULL DEFAULT 'brutal_honest',
                proactive_questions INTEGER NOT NULL DEFAULT 1,
                custom_rules TEXT DEFAULT '',
                last_gmail_sync TEXT DEFAULT '',
                last_radar_sync TEXT DEFAULT '',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS user_profile (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                linkedin_filename TEXT DEFAULT '',
                linkedin_text TEXT DEFAULT '',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS cv_library (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role_focus TEXT DEFAULT '',
                language TEXT DEFAULT 'EN',
                filename TEXT NOT NULL,
                file_path TEXT NOT NULL,
                extracted_text TEXT DEFAULT '',
                notes TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS job_evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT DEFAULT '',
                company TEXT DEFAULT '',
                url TEXT DEFAULT '',
                raw_description TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pendiente_ia',
                realistic_chance TEXT DEFAULT '',
                fit_diagnosis TEXT DEFAULT '',
                company_flag TEXT DEFAULT '',
                honest_verdict TEXT DEFAULT '',
                gaps_and_risks TEXT DEFAULT '',
                recommended_cv TEXT DEFAULT '',
                cv_tweaks TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        # Migración segura de columnas LLM en agent_config
        cols = {r[1] for r in conn.execute("PRAGMA table_info(agent_config)").fetchall()}
        migrations = {
            "llm_provider": "TEXT NOT NULL DEFAULT 'gemini'",
            "llm_model": "TEXT DEFAULT 'gemini-3.5-flash-lite'",
            "llm_api_key": "TEXT DEFAULT ''",
            "ollama_url": "TEXT DEFAULT 'http://127.0.0.1:11434'",
        }
        for col, col_def in migrations.items():
            if col not in cols:
                conn.execute(f"ALTER TABLE agent_config ADD COLUMN {col} {col_def}")


def _compute_days_since(date_str: str | None) -> int | None:
    if not date_str:
        return None
    try:
        dt = datetime.fromisoformat(date_str[:10]).date()
        return max(0, (datetime.now(timezone.utc).date() - dt).days)
    except ValueError:
        return None


def _serialize_opportunity(row: sqlite3.Row) -> dict[str, Any]:
    item = dict(row)
    ref_date = item.get("last_contact_at") or item.get("applied_at")
    item["days_since_contact"] = _compute_days_since(ref_date)
    item["days_since_applied"] = _compute_days_since(item.get("applied_at"))
    return item


def list_opportunities(
    *,
    view: str | None = None,
    status: str | None = None,
    tier: str | None = None,
    country: str | None = None,
    search: str | None = None,
) -> list[dict[str, Any]]:
    query = "SELECT * FROM opportunities WHERE 1=1"
    params: list[Any] = []

    if view == "recommendations":
        query += " AND status = 'recomendada'"
    elif view == "applications":
        query += " AND status != 'recomendada'"

    if status:
        query += " AND status = ?"
        params.append(status)
    if tier:
        query += " AND tier = ?"
        params.append(tier)
    if country:
        query += " AND LOWER(country) LIKE ?"
        params.append(f"%{country.lower()}%")
    if search:
        like = f"%{search.lower()}%"
        query += " AND (LOWER(title) LIKE ? OR LOWER(company) LIKE ? OR LOWER(notes) LIKE ? OR LOWER(ai_summary) LIKE ?)"
        params.extend([like, like, like, like])

    query += " ORDER BY updated_at DESC, id DESC"

    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()
    return [_serialize_opportunity(r) for r in rows]


def get_opportunity(opp_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM opportunities WHERE id = ?", (opp_id,)).fetchone()
    return _serialize_opportunity(row) if row else None


def create_opportunity(data: dict[str, Any]) -> dict[str, Any]:
    now = now_iso()
    status = data.get("status", "pendiente")
    if status not in VALID_STATUSES:
        raise ValueError(f"Estado inválido: {status}")

    tier = data.get("tier", "intermedio")
    if tier not in VALID_TIERS:
        raise ValueError(f"Nivel inválido: {tier}")

    company_flag = data.get("company_flag", "fiable")
    if company_flag not in VALID_COMPANY_FLAGS:
        company_flag = "fiable"

    fit_diagnosis = data.get("fit_diagnosis", "buen_encaje")
    if fit_diagnosis not in VALID_FIT_DIAGNOSES:
        fit_diagnosis = "buen_encaje"

    applied_at = data.get("applied_at") or ("" if status == "recomendada" else today_iso())
    last_contact_at = data.get("last_contact_at") or applied_at

    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO opportunities (
                title, company, country, channel, url, tier, status, salary_range,
                interest_score, company_score, company_flag, fit_score, fit_diagnosis,
                ai_summary, notes, applied_at, last_contact_at, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["title"].strip(),
                data["company"].strip(),
                (data.get("country") or "").strip(),
                (data.get("channel") or "LinkedIn").strip(),
                (data.get("url") or "").strip(),
                tier,
                status,
                (data.get("salary_range") or "").strip(),
                int(data.get("interest_score", 3)),
                int(data.get("company_score", 3)),
                company_flag,
                int(data.get("fit_score", 3)),
                fit_diagnosis,
                (data.get("ai_summary") or "").strip(),
                (data.get("notes") or "").strip(),
                applied_at,
                last_contact_at,
                now,
                now,
            ),
        )
        opp_id = cur.lastrowid
    return get_opportunity(opp_id)  # type: ignore[return-value]


def update_opportunity(opp_id: int, updates: dict[str, Any]) -> dict[str, Any] | None:
    existing = get_opportunity(opp_id)
    if not existing:
        return None

    allowed = {
        "title",
        "company",
        "country",
        "channel",
        "url",
        "tier",
        "status",
        "salary_range",
        "interest_score",
        "company_score",
        "company_flag",
        "fit_score",
        "fit_diagnosis",
        "ai_summary",
        "notes",
        "applied_at",
        "last_contact_at",
    }
    fields: list[str] = []
    values: list[Any] = []

    for key, val in updates.items():
        if key not in allowed or val is None:
            continue
        if key == "status" and val not in VALID_STATUSES:
            raise ValueError(f"Estado inválido: {val}")
        if key == "tier" and val not in VALID_TIERS:
            raise ValueError(f"Nivel inválido: {val}")
        fields.append(f"{key} = ?")
        values.append(val)

    # Si pasa de recomendada a pendiente sin fecha de envío, fijar hoy
    if (
        existing["status"] == "recomendada"
        and updates.get("status") == "pendiente"
        and not existing.get("applied_at")
        and "applied_at" not in updates
    ):
        fields.append("applied_at = ?")
        values.append(today_iso())
        if "last_contact_at" not in updates:
            fields.append("last_contact_at = ?")
            values.append(today_iso())

    if not fields:
        return existing

    fields.append("updated_at = ?")
    values.append(now_iso())
    values.append(opp_id)

    with get_connection() as conn:
        conn.execute(f"UPDATE opportunities SET {', '.join(fields)} WHERE id = ?", values)
    return get_opportunity(opp_id)


def delete_opportunity(opp_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM opportunities WHERE id = ?", (opp_id,))
    return cur.rowcount > 0


def get_stats() -> dict[str, Any]:
    apps = list_opportunities(view="applications")
    recs = list_opportunities(view="recommendations")

    by_status: dict[str, int] = {}
    by_tier: dict[str, int] = {"ambicioso": 0, "intermedio": 0, "puente": 0}
    stale_pending = 0

    for a in apps:
        st = a["status"]
        by_status[st] = by_status.get(st, 0) + 1
        if a["tier"] in by_tier:
            by_tier[a["tier"]] += 1
        if st == "pendiente" and (a.get("days_since_contact") or 0) >= 14:
            stale_pending += 1

    responded = sum(by_status.get(s, 0) for s in ("respondida", "entrevista", "oferta"))
    total_apps = len(apps)
    response_rate = round((responded / total_apps) * 100, 1) if total_apps else 0.0

    return {
        "total_applications": total_apps,
        "total_recommendations": len(recs),
        "pending": by_status.get("pendiente", 0),
        "in_progress": responded,
        "rejected": by_status.get("rechazada", 0) + by_status.get("descartada", 0),
        "ghosting": by_status.get("ghosting", 0),
        "stale_pending_14d": stale_pending,
        "response_rate_pct": response_rate,
        "by_tier": by_tier,
        "by_status": by_status,
    }


# --- Search Profiles (Rastreo por palabras clave, países, plataformas y nivel) ---


def list_search_profiles(active_only: bool = False) -> list[dict[str, Any]]:
    query = "SELECT * FROM search_profiles"
    if active_only:
        query += " WHERE active = 1"
    query += " ORDER BY id ASC"
    with get_connection() as conn:
        rows = conn.execute(query).fetchall()
    return [dict(r) for r in rows]


def create_search_profile(data: dict[str, Any]) -> dict[str, Any]:
    tier = data.get("tier", "intermedio")
    if tier not in VALID_TIERS:
        raise ValueError(f"Nivel inválido: {tier}")
    now = now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO search_profiles (name, tier, keywords, countries, platforms, notes, active, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["name"].strip(),
                tier,
                (data.get("keywords") or "").strip(),
                (data.get("countries") or "").strip(),
                (data.get("platforms") or "LinkedIn").strip(),
                (data.get("notes") or "").strip(),
                1 if data.get("active", True) else 0,
                now,
            ),
        )
        profile_id = cur.lastrowid
        row = conn.execute("SELECT * FROM search_profiles WHERE id = ?", (profile_id,)).fetchone()
    return dict(row)


def update_search_profile(profile_id: int, updates: dict[str, Any]) -> dict[str, Any] | None:
    allowed = {"name", "tier", "keywords", "countries", "platforms", "notes", "active", "last_run_at"}
    fields: list[str] = []
    values: list[Any] = []
    for k, v in updates.items():
        if k not in allowed or v is None:
            continue
        if k == "active":
            v = 1 if v else 0
        fields.append(f"{k} = ?")
        values.append(v)
    if not fields:
        return None
    values.append(profile_id)
    with get_connection() as conn:
        conn.execute(f"UPDATE search_profiles SET {', '.join(fields)} WHERE id = ?", values)
        row = conn.execute("SELECT * FROM search_profiles WHERE id = ?", (profile_id,)).fetchone()
    return dict(row) if row else None


def delete_search_profile(profile_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM search_profiles WHERE id = ?", (profile_id,))
    return cur.rowcount > 0


# --- Agent Config (frecuencia, Gmail, plataformas, honestidad) ---


def get_agent_config() -> dict[str, Any]:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM agent_config WHERE id = 1").fetchone()
        if row:
            return dict(row)
        now = now_iso()
        conn.execute(
            """
            INSERT INTO agent_config (
                id, frequency, check_gmail, check_platforms, honesty_mode,
                proactive_questions, custom_rules, updated_at
            ) VALUES (1, 'daily', 1, 1, 'brutal_honest', 1, '', ?)
            """,
            (now,),
        )
        row = conn.execute("SELECT * FROM agent_config WHERE id = 1").fetchone()
        return dict(row)


def update_agent_config(updates: dict[str, Any]) -> dict[str, Any]:
    get_agent_config()
    allowed = {
        "frequency",
        "check_gmail",
        "check_platforms",
        "honesty_mode",
        "proactive_questions",
        "custom_rules",
        "last_gmail_sync",
        "last_radar_sync",
        "llm_provider",
        "llm_model",
        "llm_api_key",
        "ollama_url",
    }
    fields: list[str] = []
    values: list[Any] = []
    for k, v in updates.items():
        if k not in allowed or v is None:
            continue
        if k in ("check_gmail", "check_platforms", "proactive_questions"):
            v = 1 if v else 0
        fields.append(f"{k} = ?")
        values.append(v)
    if fields:
        fields.append("updated_at = ?")
        values.append(now_iso())
        with get_connection() as conn:
            conn.execute(f"UPDATE agent_config SET {', '.join(fields)} WHERE id = 1", values)
    return get_agent_config()


# --- User Profile (LinkedIn PDF + mi_perfil.md) ---


def get_user_profile() -> dict[str, Any]:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM user_profile WHERE id = 1").fetchone()
        if row:
            return dict(row)
        now = now_iso()
        conn.execute(
            "INSERT INTO user_profile (id, linkedin_filename, linkedin_text, updated_at) VALUES (1, '', '', ?)",
            (now,),
        )
        row = conn.execute("SELECT * FROM user_profile WHERE id = 1").fetchone()
        return dict(row)


def save_linkedin_profile(filename: str, extracted_text: str) -> dict[str, Any]:
    get_user_profile()
    with get_connection() as conn:
        conn.execute(
            "UPDATE user_profile SET linkedin_filename = ?, linkedin_text = ?, updated_at = ? WHERE id = 1",
            (filename, extracted_text, now_iso()),
        )
    return get_user_profile()


# --- CV Library ---


def list_cvs() -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM cv_library ORDER BY created_at DESC, id DESC").fetchall()
    return [dict(r) for r in rows]


def get_cv(cv_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM cv_library WHERE id = ?", (cv_id,)).fetchone()
    return dict(row) if row else None


def create_cv(data: dict[str, Any]) -> dict[str, Any]:
    now = now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO cv_library (name, role_focus, language, filename, file_path, extracted_text, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["name"].strip(),
                (data.get("role_focus") or "").strip(),
                (data.get("language") or "EN").strip().upper(),
                data["filename"],
                data["file_path"],
                (data.get("extracted_text") or "").strip(),
                (data.get("notes") or "").strip(),
                now,
            ),
        )
        cv_id = cur.lastrowid
    return get_cv(cv_id)  # type: ignore[return-value]


def delete_cv(cv_id: int) -> dict[str, Any] | None:
    existing = get_cv(cv_id)
    if not existing:
        return None
    with get_connection() as conn:
        conn.execute("DELETE FROM cv_library WHERE id = ?", (cv_id,))
    return existing


# --- Job Evaluations (Recuadro de evaluación honesta) ---


def list_evaluations() -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM job_evaluations ORDER BY id DESC").fetchall()
    return [dict(r) for r in rows]


def get_evaluation(eval_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM job_evaluations WHERE id = ?", (eval_id,)).fetchone()
    return dict(row) if row else None


def create_evaluation(data: dict[str, Any]) -> dict[str, Any]:
    now = now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO job_evaluations (
                title, company, url, raw_description, status, created_at, updated_at
            ) VALUES (?, ?, ?, ?, 'pendiente_ia', ?, ?)
            """,
            (
                (data.get("title") or "").strip(),
                (data.get("company") or "").strip(),
                (data.get("url") or "").strip(),
                data["raw_description"].strip(),
                now,
                now,
            ),
        )
        eval_id = cur.lastrowid
    return get_evaluation(eval_id)  # type: ignore[return-value]


def update_evaluation(eval_id: int, updates: dict[str, Any]) -> dict[str, Any] | None:
    if not get_evaluation(eval_id):
        return None
    allowed = {
        "title",
        "company",
        "url",
        "status",
        "realistic_chance",
        "fit_diagnosis",
        "company_flag",
        "honest_verdict",
        "gaps_and_risks",
        "recommended_cv",
        "cv_tweaks",
    }
    fields: list[str] = []
    values: list[Any] = []
    for k, v in updates.items():
        if k not in allowed or v is None:
            continue
        fields.append(f"{k} = ?")
        values.append(v)
    if not fields:
        return get_evaluation(eval_id)
    fields.append("updated_at = ?")
    values.append(now_iso())
    values.append(eval_id)
    with get_connection() as conn:
        conn.execute(f"UPDATE job_evaluations SET {', '.join(fields)} WHERE id = ?", values)
    return get_evaluation(eval_id)


def delete_evaluation(eval_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM job_evaluations WHERE id = ?", (eval_id,))
    return cur.rowcount > 0


# --- Chat Messages ---


def list_chat_messages(limit: int = 60) -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM chat_messages ORDER BY id ASC LIMIT ?", (limit,)
        ).fetchall()
    return [dict(r) for r in rows]


def add_chat_message(role: str, content: str) -> dict[str, Any]:
    now = now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO chat_messages (role, content, created_at) VALUES (?, ?, ?)",
            (role, content, now),
        )
        row = conn.execute("SELECT * FROM chat_messages WHERE id = ?", (cur.lastrowid,)).fetchone()
    return dict(row)


def clear_chat_messages() -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM chat_messages")
