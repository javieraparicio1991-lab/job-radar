from __future__ import annotations

import json
import re
from typing import Any
from urllib.parse import urlparse

import httpx
from bs4 import BeautifulSoup

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
)


def _guess_channel(url: str) -> str:
    host = (urlparse(url).hostname or "").lower()
    mapping = {
        "linkedin": "LinkedIn",
        "infojobs": "InfoJobs",
        "indeed": "Indeed",
        "jobs.ch": "Jobs.ch",
        "stepstone": "StepStone",
        "finn.no": "FINN.no",
        "jobindex": "Jobindex",
        "glassdoor": "Glassdoor",
        "greenhouse": "Web empresa",
        "lever": "Web empresa",
        "workday": "Web empresa",
    }
    for key, label in mapping.items():
        if key in host:
            return label
    return "Web empresa"


def _extract_json_ld_job(soup: BeautifulSoup) -> dict[str, Any]:
    for script in soup.find_all("script", type="application/ld+json"):
        raw = script.string or ""
        if not raw.strip():
            continue
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            continue
        items = payload if isinstance(payload, list) else [payload]
        for item in items:
            if not isinstance(item, dict):
                continue
            if item.get("@type") == "JobPosting":
                org = item.get("hiringOrganization") or {}
                loc = item.get("jobLocation") or {}
                if isinstance(loc, list) and loc:
                    loc = loc[0]
                address = loc.get("address") if isinstance(loc, dict) else {}
                country = ""
                if isinstance(address, dict):
                    country = address.get("addressCountry") or address.get("addressLocality") or ""
                return {
                    "title": (item.get("title") or "").strip(),
                    "company": (org.get("name") if isinstance(org, dict) else str(org)).strip(),
                    "country": str(country).strip(),
                }
    return {}


async def scrape_job_url(url: str) -> dict[str, Any]:
    """Extractor ligero de metadatos y texto principal de una URL de oferta."""
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        raise ValueError("La URL debe empezar por http:// o https://")

    channel = _guess_channel(url)

    async with httpx.AsyncClient(
        follow_redirects=True,
        timeout=12.0,
        headers={"User-Agent": USER_AGENT, "Accept-Language": "es-ES,es;q=0.9,en;q=0.8"},
    ) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        html = resp.text

    soup = BeautifulSoup(html, "html.parser")
    ld = _extract_json_ld_job(soup)

    og_title = soup.find("meta", property="og:title")
    og_site = soup.find("meta", property="og:site_name")
    page_title = soup.title.string.strip() if soup.title and soup.title.string else ""

    title = ld.get("title") or (og_title["content"].strip() if og_title and og_title.get("content") else page_title)
    company = ld.get("company") or (og_site["content"].strip() if og_site and og_site.get("content") else "")
    country = ld.get("country") or ""

    # Limpieza básica de texto para guardar un extracto útil para la IA
    for tag in soup(["script", "style", "noscript", "nav", "footer"]):
        tag.decompose()
    text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
    snippet = text[:1200]

    return {
        "url": url,
        "channel": channel,
        "title": title[:160],
        "company": company[:120],
        "country": country[:80],
        "snippet": snippet,
    }
