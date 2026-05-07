# Autonomous Job Application Assistant

This project now includes:

- a FastAPI backend that exposes the job-matching agent as an API
- a React frontend for searching roles and viewing resume-fit results

## Backend

1. Create a `.env` file from `.env.example`
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the API:

```bash
uvicorn backend.main:app --reload
```

The backend exposes:

- `GET /health`
- `POST /api/job-match`

Example request body:

```json
{
  "goal": "AI Engineer",
  "location": "india",
  "limit": 3
}
```

## Frontend

1. Go to the frontend folder:

```bash
cd frontend
```

2. Copy `frontend/.env.example` to `frontend/.env`
3. Install dependencies:

```bash
npm install
```

4. Start the frontend:

```bash
npm run dev
```

The UI expects the API at `http://127.0.0.1:8000` by default.

## Chrome extension

A Chrome extension has been added under `chrome-extension/` to upload a LaTeX resume and scrape the current job posting page. The extension sends the page job description and resume text to a new backend endpoint for targeted resume-taking recommendations.

To use the extension:

1. Start the backend locally with `uvicorn backend.main:app --reload`.
2. Open Chrome and go to `chrome://extensions`.
3. Enable "Developer mode".
4. Click "Load unpacked" and select the `chrome-extension/` folder.
5. Open a job posting page, click the extension icon, upload your `.tex` resume, scrape the description, and press "Recommend tweaks".
