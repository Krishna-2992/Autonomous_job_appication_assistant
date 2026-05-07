# Resume Job Match Advisor Chrome Extension

This extension is designed to work with the existing Autonomous Job Application Assistant backend.

## How it works

- Upload a `.tex` resume file
- Scrape the current job posting text from the active browser tab
- Send both to the backend endpoint at `http://127.0.0.1:8000/api/evaluate-job-description`
- Display compatibility and improvement recommendations

## Install

1. Start the backend server:
   ```bash
   uvicorn backend.main:app --reload
   ```
2. Open Chrome and navigate to `chrome://extensions`
3. Enable Developer mode
4. Click `Load unpacked`
5. Choose the `chrome-extension/` folder

## Usage

1. Open a job posting in Chrome
2. Click the extension icon
3. Upload your LaTeX resume file
4. Click "Scrape job description"
5. Click "Recommend tweaks"
