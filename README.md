# UniDocs Ingestion Service

A FastAPI backend that prepares university documents (academic regulations,
study plans, and course syllabi) for Retrieval-Augmented Generation (RAG).

The finished service will upload, validate, store, and chunk PDF and TXT files
in a separate workspace for each project.

**Current status (M2):** settings loaded from `.env` and a versioned welcome endpoint.

## Requirements

- Python 3.10
- Miniconda
- Git

## Setup

```bash
git clone https://github.com/theonlyMoe/unidocs-ingestion.git
cd unidocs-ingestion
conda create -n unidocs python=3.10
conda activate unidocs
pip install -r src/requirements.txt
```
Create your local settings file inside `src`:

```bash
cd src
copy .env.example .env
```

On macOS or Linux, use `cp` instead of `copy`.

## Run

From the `src` folder:

```bash
uvicorn main:app --reload
```

- Welcome endpoint: http://127.0.0.1:8000/api/v1/welcome
- API docs (Swagger UI): http://127.0.0.1:8000/docs

## Project Structure

| Path | Purpose |
|---|---|
| `src/main.py` | Application entry point |
| `src/routes/` | API endpoints and request schemas |
| `src/controllers/` | Business logic |
| `src/models/` | Enums and data models |
| `src/helpers/` | Configuration |
| `src/assets/` | Uploaded files, separated by project |

## Milestone Schedule

| Milestone | Work | Due |
|---|---|---|
| M1 | Proposal, repository, and environment setup | Week 4 |
| M2 | System design, nested routes, and `.env` settings | Week 7 |
| M3 | File upload, validation, chunking, and testing | Week 12 |
| M4 | Final delivery, demo, and oral defense | Week 15 |

## M1 Reflection

- **What I did:** I created the GitHub repository, set up a Python 3.10 Conda
  environment, organized the project folders, and ran my first FastAPI endpoint.
- **What I learned:** I learned why isolated environments matter. VS Code ran my
  file with Python 3.15 instead of my project environment, so I learned to check
  the active environment first. I also learned that Uvicorn runs the app, not
  the Python file itself.
- **What I will improve:** I will move the welcome endpoint into the routes
  folder and read the app name and version from a .env file.