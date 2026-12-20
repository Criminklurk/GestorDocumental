<p align="center">
  <img src="docs/banner.svg" alt="GestorDocumental" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-E5383B?style=flat-square&labelColor=010409&logo=python&logoColor=C9D1D9" alt="Python 3.12">
  <img src="https://img.shields.io/badge/FastAPI-0.111-E5383B?style=flat-square&labelColor=010409&logo=fastapi&logoColor=C9D1D9" alt="FastAPI">
  <img src="https://img.shields.io/badge/PostgreSQL-16-E5383B?style=flat-square&labelColor=010409&logo=postgresql&logoColor=C9D1D9" alt="PostgreSQL 16">
  <img src="https://img.shields.io/badge/Docker-Compose-E5383B?style=flat-square&labelColor=010409&logo=docker&logoColor=C9D1D9" alt="Docker">
  <img src="https://img.shields.io/badge/CI-pytest-E5383B?style=flat-square&labelColor=010409&logo=githubactions&logoColor=C9D1D9" alt="CI">
</p>

<p align="center">
  <a href="#español">Español</a> · <a href="#english">English</a>
</p>

---

<a id="español"></a>

## Español

### Sobre el proyecto

Sistema de gestión documental para oficinas: un servidor central y varios equipos que entran desde el navegador. Los usuarios suben documentos de oficina y los encuentran **buscando por lo que dicen por dentro**, no solo por el nombre del archivo.

- **Búsqueda por contenido** en PDF, Word, Excel y PowerPoint, con búsqueda de texto completo de PostgreSQL en español (sin importar tildes).
- **Filtros** por tipo de archivo, área y rango de fechas.
- **Vista del texto extraído** de cada documento, descarga y eliminación.
- **Roles**: admin, editor y lector, con gestión de usuarios desde la interfaz.
- **Límites** configurables: tamaño por archivo, subidas por minuto e intentos de login.
- **Instalación en un clic** para Windows, Mac y Linux, con contraseñas aleatorias generadas automáticamente.
- **Respaldos** manuales o automáticos diarios, y restauración entre sistemas operativos.
- **Acceso desde otros equipos** por la red local o por Tailscale.
- Interfaz en **español e inglés**.

### Capturas

> Documentos ficticios de ejemplo.

| Documentos | Búsqueda por contenido |
| --- | --- |
| ![Documentos](docs/screenshots/documentos.webp) | ![Búsqueda](docs/screenshots/busqueda.webp) |

<p align="center"><img src="docs/screenshots/detalle.webp" alt="Texto extraído" width="80%"></p>

### Stack

| Capa | Tecnología |
| --- | --- |
| API | FastAPI · Pydantic 2 · Uvicorn |
| Base de datos | PostgreSQL 16 (búsqueda de texto completo + `unaccent`) · SQLAlchemy |
| Extracción de texto | pdfplumber · python-docx · openpyxl · python-pptx |
| Autenticación | JWT (PyJWT) · bcrypt |
| Frontend | HTML + JavaScript, servido por la propia API |
| Infraestructura | Docker Compose · scripts para Windows (PowerShell) y Mac/Linux (bash) |
| Calidad | pytest + cobertura · GitHub Actions · Dependabot |

### Arquitectura

```mermaid
flowchart LR
    U[Navegadores<br/>red local o Tailscale] -->|HTTP :80| A[API FastAPI<br/>+ frontend]
    A --> P[Parser<br/>PDF · Word · Excel · PowerPoint]
    P --> D[(PostgreSQL<br/>texto completo)]
    A --> D
    A --> F[/uploads<br/>archivos/]
    B[Respaldos<br/>backup / restaurar] --> D
    B --> F
```

La base de datos no se publica fuera de Docker: solo la API la ve.

| Método | Ruta | Descripción |
| --- | --- | --- |
| `POST` | `/auth/login` | Inicia sesión y devuelve un JWT |
| `GET` | `/documentos/` | Busca y filtra documentos |
| `POST` | `/documentos/` | Sube un documento y extrae su texto |
| `GET` | `/documentos/{id}` | Detalle con el texto extraído |
| `GET` | `/documentos/{id}/descargar` | Descarga el archivo |
| `GET` / `POST` | `/areas/` | Lista o crea áreas |
| `GET` / `POST` | `/usuarios/` | Lista o crea usuarios |

### Cómo ejecutarlo

Requisito: Docker Desktop, con el puerto 80 libre.

- **Windows:** clic derecho en `instalar.ps1` → *Ejecutar con PowerShell*.
- **Mac / Linux:** `./instalar.command`

El instalador crea el `.env` con contraseñas aleatorias, levanta los contenedores y muestra las direcciones para entrar. Luego abre http://localhost.

Instalación manual:

```sh
git clone https://github.com/Criminklurk/GestorDocumental.git
cd GestorDocumental
cp .env.example .env     # cambia POSTGRES_PASSWORD y SECRET_KEY
docker compose up -d --build
```

El manual completo (respaldos, acceso remoto, roles, límites y pruebas) está en [`docs/MANUAL.md`](docs/MANUAL.md). Las decisiones de diseño están en [`DECISIONS.md`](DECISIONS.md).

<p align="right"><a href="#español">↑ Arriba</a></p>

---

<a id="english"></a>

## English

### About

Document management system for offices: one central server and several computers that connect through the browser. Users upload office documents and find them **by searching what they say inside**, not just by file name.

- **Content search** across PDF, Word, Excel and PowerPoint, using PostgreSQL full-text search in Spanish (accent-insensitive).
- **Filters** by file type, area and date range.
- **Extracted-text view** for each document, plus download and delete.
- **Roles**: admin, editor and reader, with user management from the UI.
- **Configurable limits**: file size, uploads per minute and login attempts.
- **One-click install** for Windows, Mac and Linux, with random passwords generated automatically.
- **Backups**, manual or daily, and restore across operating systems.
- **Access from other computers** over the local network or Tailscale.
- UI in **Spanish and English**.

### Screenshots

> Fictitious sample documents.

| Documents | Content search |
| --- | --- |
| ![Documents](docs/screenshots/documentos.webp) | ![Search](docs/screenshots/busqueda.webp) |

<p align="center"><img src="docs/screenshots/detalle.webp" alt="Extracted text" width="80%"></p>

### Stack

| Layer | Technology |
| --- | --- |
| API | FastAPI · Pydantic 2 · Uvicorn |
| Database | PostgreSQL 16 (full-text search + `unaccent`) · SQLAlchemy |
| Text extraction | pdfplumber · python-docx · openpyxl · python-pptx |
| Auth | JWT (PyJWT) · bcrypt |
| Frontend | HTML + JavaScript, served by the API |
| Infrastructure | Docker Compose · scripts for Windows (PowerShell) and Mac/Linux (bash) |
| Quality | pytest + coverage · GitHub Actions · Dependabot |

### Architecture

```mermaid
flowchart LR
    U[Browsers<br/>LAN or Tailscale] -->|HTTP :80| A[FastAPI<br/>+ frontend]
    A --> P[Parser<br/>PDF · Word · Excel · PowerPoint]
    P --> D[(PostgreSQL<br/>full-text)]
    A --> D
    A --> F[/uploads<br/>files/]
    B[Backups<br/>backup / restore] --> D
    B --> F
```

The database is not exposed outside Docker: only the API can reach it.

| Method | Route | Description |
| --- | --- | --- |
| `POST` | `/auth/login` | Log in and get a JWT |
| `GET` | `/documentos/` | Search and filter documents |
| `POST` | `/documentos/` | Upload a document and extract its text |
| `GET` | `/documentos/{id}` | Detail with extracted text |
| `GET` | `/documentos/{id}/descargar` | Download the file |
| `GET` / `POST` | `/areas/` | List or create areas |
| `GET` / `POST` | `/usuarios/` | List or create users |

### Run locally

Requires Docker Desktop with port 80 free.

- **Windows:** right-click `instalar.ps1` → *Run with PowerShell*.
- **Mac / Linux:** `./instalar.command`

The installer creates the `.env` with random passwords, starts the containers and prints the addresses to use. Then open http://localhost.

Manual setup:

```sh
git clone https://github.com/Criminklurk/GestorDocumental.git
cd GestorDocumental
cp .env.example .env     # change POSTGRES_PASSWORD and SECRET_KEY
docker compose up -d --build
```

The full manual (backups, remote access, roles, limits and tests) is in [`docs/MANUAL.md`](docs/MANUAL.md). Design decisions are in [`DECISIONS.md`](DECISIONS.md).

<p align="right"><a href="#english">↑ Top</a></p>
