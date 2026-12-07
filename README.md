# Job Radar

**[English](#english) · [Español](#español)**

---

## English

A **local-first**, minimalist, open-source job application tracker & **AI recommendation inbox** powered by SQLite, FastAPI, and **MCP (Model Context Protocol)** — built to work seamlessly with AI agents like **Gemini** and **Claude**.

All your data stays in a single local SQLite file on your machine: no cloud, no subscriptions, no tracking.

### Key Features
- **Minimalist light UI + slide-over detail drawer:** clean scannable list of applications with instant status updates and days since last contact.
- **3-tier search strategy:**
  1. **Stretch (`ambicioso`):** high-salary / aspirational roles.
  2. **Target (`intermedio`):** primary target markets (e.g., Switzerland, Germany, Denmark, Norway, Finland, Ireland).
  3. **Bridge (`puente`):** accessible Plan B roles to build momentum.
- **Triple rating system:** personal interest (1–5), company reliability (`Trusted` / `Caution` / `Possible ghost company`), and fit diagnosis (`Strong fit` / `Stretch` / `Overqualified` / `Missing skills`).
- **AI Recommendation Inbox:** agents evaluate jobs against your local `mi_perfil.md` and save structured verdicts; promote to sent applications with one click.
- **Lightweight URL scraper:** paste a job listing URL to prefill title, company, and channel.
- **Bilingual UI (ES / EN):** instant language switcher in the header.
- **Built-in MCP Server:** let Claude, Gemini, or any MCP-compatible agent read your profile, scan your search profiles, and update your pipeline daily.

### Quick Start
```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python -m app.seed   # Optional demo data
uvicorn app.main:app --reload --port 8000
```
On Windows, you can double-click **`Abrir Job Radar.bat`** to start the server and open `http://127.0.0.1:8000` automatically, or run **`Crear acceso directo.bat`** to install a Desktop (or custom folder) shortcut.

### Connect an AI Agent (MCP)
1. Copy `mi_perfil.example.md` to `mi_perfil.md` (git-ignored) and fill in your background.
2. Add the MCP server to Claude Desktop, Antigravity, Cursor, etc.:
```json
{
  "mcpServers": {
    "job-radar": {
      "command": "python",
      "args": ["-m", "app.mcp_server"],
      "cwd": "/path/to/job-radar"
    }
  }
}
```

---

## Español

Panel **local-first**, minimalista y de código abierto para gestionar tus candidaturas de empleo y recibir **recomendaciones analizadas por agentes de IA** (Gemini, Claude, etc.) mediante **MCP (Model Context Protocol)**.

Todos tus datos viven en un único archivo **SQLite** en tu ordenador: sin nube, sin suscripciones y sin compartir tu búsqueda con terceros.

### Características principales
- **Interfaz blanca y minimalista + panel lateral de detalle:** lista limpia de candidaturas con contador automático de días desde el último email o contacto.
- **Estrategia en 3 niveles:**
  1. **Ambicioso (Stretch):** alto salario / mayor exigencia.
  2. **Intermedio (Objetivo):** mercados objetivo de alto poder adquisitivo (Suiza, Alemania, Dinamarca, Noruega, Finlandia, Irlanda, etc.).
  3. **Puente (Plan B):** opciones más accesibles para ganar tracción rápida.
- **Triple valoración:** interés personal (1–5), valoración de empresa (con semáforo `Fiable` / `Precaución` / `Posible fantasma`) y diagnóstico de encaje (`Buen encaje`, `Stretch`, `Sobrecualificado`, `Faltan requisitos`).
- **Buzón de recomendaciones IA:** los agentes analizan ofertas contra tu `mi_perfil.md` local y con un clic las pasas a candidaturas enviadas o las descartas.
- **Extractor ligero de URLs:** pega un enlace de oferta para pre-rellenar título, empresa y canal automáticamente.
- **Bilingüe (ES / EN):** selector de idioma directo en la barra superior.
- **Servidor MCP incluido:** conecta Claude, Gemini o cualquier cliente compatible con MCP para leer tu perfil, consultar tus perfiles de rastreo y actualizar tu base de datos a diario.

### Instalación rápida
```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python -m app.seed   # Datos de ejemplo opcionales
uvicorn app.main:app --reload --port 8000
```
En Windows puedes hacer doble clic en **`Abrir Job Radar.bat`** para arrancar el servidor y abrir `http://127.0.0.1:8000` automáticamente, o ejecutar **`Crear acceso directo.bat`** para crear un acceso directo en tu Escritorio o en la carpeta que elijas.

## License / Licencia
MIT
