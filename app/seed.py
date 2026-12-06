"""Carga datos de ejemplo realistas para probar el panel la primera vez."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

from app import db


def days_ago(n: int) -> str:
    return (datetime.now(timezone.utc).date() - timedelta(days=n)).isoformat()


def seed_demo_data() -> None:
    db.init_db()
    if db.list_opportunities() or db.list_search_profiles():
        print("La base de datos ya contiene datos; no se sobrescribe.")
        return

    # 3 perfiles de rastreo (uno por nivel)
    profiles = [
        {
            "name": "Nivel 1 · Ambicioso (Alto salario)",
            "tier": "ambicioso",
            "keywords": "Lead, Principal, Staff, Manager",
            "countries": "Suiza, Alemania, Remoto Europa",
            "platforms": "LinkedIn, Jobs.ch, webs de empresas",
            "notes": "Puestos exigentes con salto salarial fuerte. Aceptable si falta 1-2 requisitos.",
        },
        {
            "name": "Nivel 2 · Objetivo (Alto poder adquisitivo)",
            "tier": "intermedio",
            "keywords": "Senior, Specialist, Engineer, Analyst",
            "countries": "Suiza, Alemania, Dinamarca, Noruega, Finlandia, Irlanda",
            "platforms": "LinkedIn, Jobs.ch, StepStone, FINN.no, Jobindex",
            "notes": "Priorizar empresas producto con inglés como idioma de trabajo. Filtrar empresas fantasma.",
        },
        {
            "name": "Nivel 3 · Plan B / Puente",
            "tier": "puente",
            "keywords": "Mid-level, Operations, Coordinator, Developer",
            "countries": "España, Irlanda, Remoto UE",
            "platforms": "LinkedIn, InfoJobs, Indeed",
            "notes": "Opciones más accesibles para ganar tracción rápida sin ser puestos precarios.",
        },
    ]
    for p in profiles:
        db.create_search_profile(p)

    # Ejemplos de candidaturas enviadas
    demos = [
        {
            "title": "Senior Product Operations Manager",
            "company": "Helvetia Digital AG",
            "country": "Suiza",
            "channel": "Jobs.ch",
            "url": "https://www.jobs.ch",
            "tier": "ambicioso",
            "status": "pendiente",
            "salary_range": "125k–140k CHF",
            "interest_score": 5,
            "company_score": 5,
            "company_flag": "fiable",
            "fit_score": 4,
            "fit_diagnosis": "stretch",
            "ai_summary": "Empresa sólida en Zúrich. El salario es excelente; piden alemán B1 como plus, pero el equipo trabaja en inglés.",
            "notes": "Enviado CV_EN_v2.pdf",
            "applied_at": days_ago(16),
            "last_contact_at": days_ago(16),
        },
        {
            "title": "Operations & Analytics Specialist",
            "company": "NordicFlow ApS",
            "country": "Dinamarca",
            "channel": "LinkedIn",
            "url": "https://www.linkedin.com/jobs",
            "tier": "intermedio",
            "status": "entrevista",
            "salary_range": "65k–75k EUR",
            "interest_score": 4,
            "company_score": 5,
            "company_flag": "fiable",
            "fit_score": 5,
            "fit_diagnosis": "buen_encaje",
            "ai_summary": "Encaje muy alto con tu experiencia. Cultura nórdica, 100% inglés y apoyo de reubicación.",
            "notes": "Primera llamada hecha con RRHH; esperando prueba técnica.",
            "applied_at": days_ago(9),
            "last_contact_at": days_ago(2),
        },
        {
            "title": "Project Coordinator (Remote)",
            "company": "Iberia Tech Solutions",
            "country": "España",
            "channel": "Email",
            "tier": "puente",
            "status": "rechazada",
            "salary_range": "34k–38k EUR",
            "interest_score": 2,
            "company_score": 3,
            "company_flag": "precaucion",
            "fit_score": 3,
            "fit_diagnosis": "sobrecualificado",
            "ai_summary": "Perfil por debajo de tu nivel real; probablemente buscarán a alguien más junior por presupuesto.",
            "notes": "Respondieron por email que cerraban proceso.",
            "applied_at": days_ago(12),
            "last_contact_at": days_ago(5),
        },
        # Ejemplos en el Buzón de Recomendaciones IA
        {
            "title": "Data & Process Lead",
            "company": "FjordGrid AS",
            "country": "Noruega",
            "channel": "FINN.no",
            "url": "https://www.finn.no/job",
            "tier": "intermedio",
            "status": "recomendada",
            "salary_range": "850k–980k NOK",
            "interest_score": 5,
            "company_score": 5,
            "company_flag": "fiable",
            "fit_score": 4,
            "fit_diagnosis": "buen_encaje",
            "ai_summary": "Empresa energética real en Oslo con crecimiento estable. Te falta experiencia directa con PowerBI avanzado, pero el resto encaja al 90%.",
        },
        {
            "title": "Global Remote Operations Lead",
            "company": "Apex Synergy Talent Ltd.",
            "country": "Irlanda",
            "channel": "LinkedIn",
            "tier": "ambicioso",
            "status": "recomendada",
            "salary_range": "95k EUR (sin confirmar)",
            "interest_score": 2,
            "company_score": 1,
            "company_flag": "fantasma",
            "fit_score": 3,
            "fit_diagnosis": "faltan_requisitos",
            "ai_summary": "Alerta: oferta republicada 5 veces en 3 meses, web genérica sin equipo visible en LinkedIn. Posible empresa fantasma para captar CVs.",
        },
    ]
    for item in demos:
        db.create_opportunity(item)

    print("Datos de ejemplo creados correctamente.")


if __name__ == "__main__":
    seed_demo_data()
