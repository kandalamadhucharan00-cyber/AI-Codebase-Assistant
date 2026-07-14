# 🤖 AI Codebase Assistant

> **Production-grade AI-powered codebase intelligence platform for code analysis, documentation, and intelligent Q&A**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.139+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.3+-61DAFB.svg)](https://reactjs.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

AI Codebase Assistant is an intelligent platform that helps developers understand, analyze, and interact with their codebases using advanced AI and RAG (Retrieval-Augmented Generation) technology. Upload your project, get instant insights, and chat with your code.

## ✨ Key Features

### 🚀 Core Capabilities
- **📦 Project Upload** - Secure ZIP file upload with validation (up to 100MB)
- **🔍 Smart Code Scanner** - Intelligent file analysis with language detection
- **🧠 Vector Indexing** - Semantic code search using ChromaDB and embeddings
- **💬 AI-Powered Chat** - RAG-based Q&A with Google Gemini 2.5 Flash
- **📝 Code Documentation** - Automated documentation generation
- **🧪 Test Generation** - AI-powered test case creation
- **🔒 Security Scanning** - Vulnerability detection and security analysis
- **♻️ Code Refactoring** - Intelligent refactoring suggestions
- **📊 Repository Analytics** - Comprehensive codebase statistics
- **🔎 Code Explanation** - Detailed code analysis and explanations
- **🔗 GitHub Integration** - Direct repository import support

### 🎯 Advanced Features
- **Context-Aware Conversations** - Maintains chat history for follow-up questions
- **Source Citations** - Every answer includes file references and line numbers
- **Multi-Language Support** - Python, JavaScript, TypeScript, Java, C++, and more
- **Clean Architecture** - Modular design following best practices
- **RESTful API** - Well-documented OpenAPI/Swagger interface
- **Docker Support** - Containerized deployment ready

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (React + Vite)                 │
│          Modern UI with Tailwind CSS & Framer Motion        │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP/REST API
┌─────────────────────▼───────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌────────────┐  ┌────────────┐  ┌─────────────────────┐   │
│  │   API      │  │  Services  │  │   RAG Pipeline      │   │
│  │  Routers   │─▶│  Business  │─▶│  - Chunking         │   │
│  │            │  │   Logic    │  │  - Embeddings       │   │
│  └────────────┘  └────────────┘  │  - Retrieval        │   │
│                                   │  - LLM Integration  │   │
│                                   └─────────────────────┘   │
└─────────────────────┬───────────────────────────────────────┘
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
  ┌───────────────┐       ┌──────────────┐
  │   ChromaDB    │       │ Google Gemini│
  │ Vector Store  │       │  2.5 Flash   │
  └───────────────┘       └──────────────┘
```

## 🛠️ Tech Stack

### Backend
- **Framework:** FastAPI (Python 3.11+)
- **LLM:** Google Gemini 2.5 Flash via LangChain
- **Vector Database:** ChromaDB
- **Embeddings:** Sentence Transformers
- **Server:** Uvicorn (ASGI)

### Frontend
- **Framework:** React 18.3+
- **Build Tool:** Vite 5.4+
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **Animations:** Framer Motion
- **HTTP Client:** Axios
- **Markdown:** react-markdown with syntax highlighting

### DevOps
- **Containerization:** Docker & Docker Compose
- **Web Server:** Nginx (for production)
- **Environment:** python-dotenv

## 📁 Project Structure

```
AI-Codebase-Assistant/
│
├── backend/                  # FastAPI backend service
│   ├── app/
│   │   ├── api/              # API endpoints & routers
│   │   ├── services/         # Business logic layer
│   │   ├── rag/              # RAG pipeline components
│   │   │   ├── chunker.py            # Code chunking logic
│   │   │   ├── embedding_service.py  # Embedding generation
│   │   │   ├── llm_service.py        # Gemini integration
│   │   │   ├── retriever.py          # Vector search
│   │   │   └── vector_store.py       # ChromaDB wrapper
│   │   ├── schemas/          # Pydantic models
│   │   ├── core/             # Configuration & logging
│   │   ├── utils/            # Helper utilities
│   │   ├── uploads/          # User project storage
│   │   └── vector_db/        # ChromaDB persistence
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/                 # React frontend application
│   ├── src/
│   │   ├── pages/            # Page components
│   │   ├── components/       # Reusable components
│   │   ├── api/              # API client
│   │   └── hooks/            # Custom React hooks
│   ├── package.json
│   └── .env.example
│
├── docker-compose.yml        # Docker orchestration
├── Dockerfile                # Container definition
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites
- **Python:** 3.11 or higher
- **Node.js:** 16+ and npm
- **Google Gemini API Key:** Get from [Google AI Studio](https://makersuite.google.com/app/apikey)

### 1️⃣ Clone Repository
```bash
git clone https://github.com/kandalamadhucharan00-cyber/AI-Codebase-Assistant.git
cd AI-Codebase-Assistant
```

### 2️⃣ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\Activate.ps1
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Run backend
python -m uvicorn app.main:app --reload
```

Backend will start at: **http://127.0.0.1:8000**

### 3️⃣ Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Edit .env if needed (default: http://127.0.0.1:8000)

# Run frontend
npm run dev
```

Frontend will start at: **http://127.0.0.1:5173**

### 4️⃣ Quick Start Script (Windows)

```powershell
# Run both services with one command
.\start-project.ps1
```

## 🐳 Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Services will be available at:
# - Frontend: http://localhost:80
# - Backend: http://localhost:8000
```

## 🔧 Configuration

### Backend Environment Variables (`backend/.env`)

```env
# Server Configuration
ENV=development
HOST=127.0.0.1
PORT=8000

# Google Gemini API
GEMINI_API_KEY=your_api_key_here

# Logging
LOG_LEVEL=INFO
LOG_JSON=false

# CORS (comma-separated)
CORS_ORIGINS=http://localhost:5173,http://localhost
```

### Frontend Environment Variables (`frontend/.env`)

```env
# Backend API URL
VITE_API_BASE_URL=http://127.0.0.1:8000
```

## 📚 API Documentation

Once the backend is running, access interactive API documentation:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check |
| `POST` | `/upload` | Upload project ZIP |
| `POST` | `/scan/{project_id}` | Scan codebase |
| `POST` | `/index/{project_id}` | Generate embeddings |
| `POST` | `/chat` | Chat with codebase |
| `POST` | `/code-review` | Generate code review |
| `POST` | `/generate-docs` | Create documentation |
| `POST` | `/generate-tests` | Generate test cases |
| `POST` | `/security-scan` | Security analysis |
| `POST` | `/search` | Search codebase |

## 💡 Usage Workflow

1. **Upload** - Drop your project ZIP file (max 100MB)
2. **Scan** - System analyzes file structure and languages
3. **Index** - Creates vector embeddings for semantic search
4. **Chat** - Ask questions about your code naturally
5. **Analyze** - Get code reviews, documentation, tests, etc.

### Example Chat Queries
- "What does the authentication flow look like?"
- "Explain how the payment processing works"
- "What security vulnerabilities exist in the code?"
- "Generate unit tests for the user service"
- "Create documentation for the API endpoints"

## 🎯 Use Cases

- **Code Understanding** - Quickly understand unfamiliar codebases
- **Documentation** - Auto-generate comprehensive documentation
- **Code Reviews** - AI-powered code review and suggestions
- **Testing** - Generate test cases automatically
- **Security Audits** - Identify vulnerabilities and security issues
- **Refactoring** - Get intelligent refactoring suggestions
- **Onboarding** - Help new developers understand projects faster

## 🔒 Security

- ✅ ZIP bomb protection
- ✅ Path traversal prevention
- ✅ File size limits (100MB)
- ✅ File type validation
- ✅ Secure extraction with sanitization
- ✅ Environment variable isolation
- ✅ CORS configuration
- ⚠️ **Never commit `.env` files with real API keys**

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm run test
```

## 📊 Screenshots

### Upload Interface
![Upload](screenshots/.gitkeep)

### Chat Interface
![Chat](screenshots/.gitkeep)

### Code Analysis
![Analysis](screenshots/.gitkeep)

*Screenshots coming soon*

## 🗺️ Roadmap

- [ ] Multi-file code generation
- [ ] Git integration for version control
- [ ] Real-time collaboration features
- [ ] Support for more LLM providers
- [ ] Advanced code metrics and analytics
- [ ] Integration with popular IDEs
- [ ] Custom code rules and templates
- [ ] Export reports in multiple formats

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Kandala Madhu Charan**

- GitHub: [@kandalamadhucharan00-cyber](https://github.com/kandalamadhucharan00-cyber)
- Repository: [AI-Codebase-Assistant](https://github.com/kandalamadhucharan00-cyber/AI-Codebase-Assistant)

## 🙏 Acknowledgments

- Google Gemini for LLM capabilities
- ChromaDB for vector storage
- FastAPI for the backend framework
- React team for the frontend framework
- LangChain for RAG orchestration

## 📞 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the [API documentation](http://127.0.0.1:8000/docs)
- Review the [PROJECT_STATUS.md](PROJECT_STATUS.md) for setup details

---

**⭐ Star this repository if you find it helpful!**
