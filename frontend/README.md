# AI Codebase Assistant - Frontend

A production-style React + Vite frontend for the existing FastAPI backend.

## Setup

1. Install dependencies:
   ```bash
   npm install
   ```
2. Copy the environment example:
   ```bash
   copy .env.example .env
   ```
3. Run the dev server:
   ```bash
   npm run dev
   ```

The app expects the backend to be running at http://localhost:8000.

## Included experience

- Dashboard with workspace metrics
- Upload flow for ZIP archives
- Project list with reindex and delete actions
- Chat UI for /chat with markdown, syntax highlighting, and answer metadata
- Settings page for workspace configuration
