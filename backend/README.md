# AI Codebase Assistant - Backend

This is the FastAPI backend service for the AI Codebase Assistant.

## Prerequisites

- Python 3.11+
- Virtual Environment tool (`venv`)

## Getting Started

Follow these steps to run the application locally:

### 1. Set Up Virtual Environment

In the `backend` directory, create and activate a Python virtual environment:

#### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

Install the required packages:
```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables

Copy the `.env.example` template to `.env` if not already done:
```bash
cp .env.example .env
```
Fill in the `GEMINI_API_KEY` or other environment variables inside `.env`.

### 4. Run the Server

Start the development server using Uvicorn:
```bash
uvicorn app.main:app --reload
```

The application will start on [http://localhost:8000](http://localhost:8000).

### 5. API Endpoints

- **Health Check**: [GET http://localhost:8000/health](http://localhost:8000/health)
- **Interactive Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
