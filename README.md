# UniDocs Ingestion Service
 
A FastAPI backend that prepares university documents (academic regulations,
study plans, and course syllabi) for Retrieval-Augmented Generation (RAG).
 
The service uploads, validates, stores, and chunks PDF and TXT files. Each
project has its own folder, so documents from different topics never mix.
 
**Current status (M4):** the project is complete. Upload, validation, and
chunking work and are covered by a Postman collection.

## Requirements
 
- Python 3.10
- Miniconda
- Git
- Postman (only for running the tests)
 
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
 
## Settings
 
All settings are read from `src/.env`. Restart the server after changing them.
 
| Variable | Purpose |
|---|---|
| `APP_NAME`, `APP_VERSION` | Details shown by the welcome endpoint |
| `FILE_ALLOWED_TYPES` | Accepted file types |
| `FILE_MAX_SIZE_MB` | Largest accepted file |
| `FILE_READ_SIZE_BYTES` | Size of each piece read during upload |
| `FILE_STORAGE_DIR` | Folder for uploaded files |
| `DEFAULT_CHUNK_SIZE` | Characters in a chunk when the request gives none |
| `DEFAULT_CHUNK_OVERLAP` | Characters repeated between neighboring chunks |
 
## Endpoints
 
| Method | Path | Purpose |
|---|---|---|
| GET | `/api/v1/welcome` | Return the app name and version |
| POST | `/api/v1/data/upload/{project_id}` | Validate and store one file |
| POST | `/api/v1/data/process/{project_id}` | Split a stored file into chunks |
 
Upload a file first, then send its `file_id` to the process endpoint:
 
```json
{
  "file_id": "1f7ad4f2f5e8_Withdrawal-Rules.txt",
  "chunk_size": 500,
  "chunk_overlap": 50
}
```
 
`chunk_size` and `chunk_overlap` are optional. The overlap must be smaller than
the chunk size.
 
## Tests
 
1. Create the test files:
 
   ```bash
   python tests/create_test_files.py
   ```
 
   They are saved in `Postman/files` in your user folder, which is the default
   working directory of Postman.
 
2. Start the server.
3. Import `tests/UniDocs.postman_collection.json` into Postman and run the
   whole collection in order.
 
## Project Structure
 
| Path | Purpose |
|---|---|
| `src/main.py` | Application entry point |
| `src/routes/` | API endpoints and request schemas |
| `src/controllers/` | Business logic |
| `src/models/` | Response signals |
| `src/helpers/` | Configuration |
| `src/assets/` | Uploaded files, separated by project |
| `tests/` | Postman collection and test file generator |
 
## Known Limits
 
- Scanned PDFs are rejected because they have no text and need OCR.
- Some Arabic PDFs store their letters in reverse order, so their chunks are
  not readable. Use a TXT version of these documents.
 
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
 