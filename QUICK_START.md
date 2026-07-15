# 🚀 QUICK START - AI Codebase Assistant

**Everything is running and ready to test!**

---

## ✅ Services Status

### Backend (FastAPI)
- **Status:** ✅ RUNNING
- **URL:** http://127.0.0.1:8000
- **Health:** http://127.0.0.1:8000/health

### Frontend (React)
- **Status:** ✅ RUNNING  
- **URL:** http://127.0.0.1:5173

---

## 🎯 TEST LINKS (Click to Open)

### 1️⃣ Test Interface (Easiest Way)
**📝 Interactive Test Page:**
- **File:** `test-upload.html` (open in browser)
- **Features:** Upload, scan, index, and chat - all in one page
- **Use this first** for quick testing!

### 2️⃣ Main Application
**🎨 Full Frontend:**
- http://127.0.0.1:5173

### 3️⃣ API Testing
**📚 Swagger UI (Interactive API Docs):**
- http://127.0.0.1:8000/docs
- **Best for:** Testing individual endpoints

**📖 ReDoc (Beautiful API Documentation):**
- http://127.0.0.1:8000/redoc

### 4️⃣ Health Check
**💚 Backend Health:**
- http://127.0.0.1:8000/health

---

## 🧪 COMPLETE TEST WORKFLOW

### Method 1: Use Test Interface (Recommended for Quick Testing)

1. **Open:** `test-upload.html` in your browser
2. **Upload:** Drag & drop `test-project.zip` or click to browse
3. **Click:** "Upload Project" button
4. **Wait:** Get your project_id
5. **Click:** "Scan Project" to analyze files
6. **Click:** "Index Project" to create embeddings (wait 30-60 sec)
7. **Click:** "Test Chat" and ask a question
8. **Done:** ✅ If you get an answer, everything works!

### Method 2: Use Frontend Application

1. **Open:** http://127.0.0.1:5173
2. **Navigate:** Click "Upload" in sidebar
3. **Upload:** Your ZIP file (or use `test-project.zip`)
4. **Wait:** Note the project_id from success message
5. **Navigate:** Click "Chat" in sidebar
6. **Select:** Your project from dropdown
7. **Ask:** "What does this code do?"
8. **Receive:** AI-generated answer with source citations

### Method 3: Use API Documentation

1. **Open:** http://127.0.0.1:8000/docs
2. **Find:** `/upload` endpoint
3. **Click:** "Try it out"
4. **Upload:** Choose file
5. **Execute:** Get project_id
6. **Repeat:** For `/scan/{project_id}`, `/index/{project_id}`, `/chat`

---

## 📝 EXAMPLE TEST WORKFLOW

```
Step 1: Upload
POST http://127.0.0.1:8000/upload
File: test-project.zip
Response: { "project_id": "abc-123-def-456", ... }

Step 2: Scan
POST http://127.0.0.1:8000/scan/abc-123-def-456
Response: { "total_files": 3, "supported_files": 3, ... }

Step 3: Index
POST http://127.0.0.1:8000/index/abc-123-def-456
Response: { "chunks_created": 15, "embeddings_generated": 15, ... }

Step 4: Chat
POST http://127.0.0.1:8000/chat
Body: { "project_id": "abc-123-def-456", "question": "What does main.py do?" }
Response: { "answer": "The main.py file contains...", "sources": [...] }
```

---

## 🐛 TROUBLESHOOTING

### Upload Shows Network Error?

**Check 1:** Is backend running?
```
Visit: http://127.0.0.1:8000/health
Should show: { "status": "healthy", ... }
```

**Check 2:** Is CORS configured?
```
Backend should allow: http://127.0.0.1:5173
Already configured in backend/.env ✅
```

**Check 3:** Is frontend pointing to correct API?
```
File: frontend/.env
Should have: VITE_API_BASE_URL=http://127.0.0.1:8000
Already configured ✅
```

**Quick Fix:**
```bash
# Restart both services
# Terminal 1 (Backend)
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload --host 0.0.0.0

# Terminal 2 (Frontend)
cd frontend
npm run dev
```

---

### Chat Returns No Answer?

**Check 1:** Did you index the project?
- You must run scan AND index before chatting
- Indexing takes 30-60 seconds

**Check 2:** Is GEMINI_API_KEY set?
```
File: backend/.env
Check: GEMINI_API_KEY=your_actual_key_here
Already set ✅
```

**Check 3:** Is backend showing errors?
- Check the terminal running uvicorn
- Look for red error messages

**Quick Fix:**
```bash
# Restart backend to reload .env
Ctrl+C in backend terminal
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
```

---

### Files Not Scanning?

**Check:** Project uploaded successfully?
```
Look in: backend/app/uploads/
You should see a folder with UUID name
Inside should be your extracted files
```

**Check:** Using correct project_id?
```
Use the EXACT project_id from upload response
Format: abc-123-def-456 (UUID)
```

---

## 📊 SUCCESS INDICATORS

Your app is working when you see:

✅ **Upload:** Returns project_id  
✅ **Scan:** Shows file count and languages  
✅ **Index:** Creates chunks and embeddings  
✅ **Chat:** Returns AI answer with sources  
✅ **No Errors:** Browser console shows no errors (Press F12)  
✅ **Backend Logs:** No red error messages in terminal  

---

## 🎓 TESTING TIPS

### Tip 1: Start Small
Use `test-project.zip` (3 files) for first test. Don't upload huge projects initially.

### Tip 2: Watch Backend Logs
The terminal running uvicorn shows what's happening. Errors appear here first.

### Tip 3: Use Browser DevTools
Press F12 → Network tab to see API requests. Console tab shows JavaScript errors.

### Tip 4: Test Endpoints Individually
Use Swagger UI (http://127.0.0.1:8000/docs) to test each endpoint separately.

### Tip 5: Clear Data If Needed
Delete folders in `backend/app/uploads/` and `backend/app/vector_db/` to start fresh.

---

## 📁 TEST FILE INCLUDED

**File:** `test-project.zip`
**Contents:**
- `main.py` - Simple Python functions
- `utils.py` - Utility functions
- `README.md` - Documentation

**Use this file for testing!**

---

## 🔗 ALL IMPORTANT LINKS

### Application:
- 🎨 Frontend: http://127.0.0.1:5173
- 🔧 Backend Health: http://127.0.0.1:8000/health
- 📚 API Docs: http://127.0.0.1:8000/docs
- 📖 ReDoc: http://127.0.0.1:8000/redoc

### Test Files:
- 🧪 Test Interface: Open `test-upload.html`
- 📦 Test Data: `test-project.zip`
- 📝 Testing Guide: `TESTING_GUIDE.md`

### GitHub:
- 📂 Repository: https://github.com/kandalamadhucharan00-cyber/AI-Codebase-Assistant
- 📄 README: https://github.com/kandalamadhucharan00-cyber/AI-Codebase-Assistant#readme

### External:
- 🔑 Get Gemini API Key: https://makersuite.google.com/app/apikey

---

## ⚡ QUICK COMMANDS

### Check If Services Are Running:
```bash
# Should return process info
netstat -ano | findstr :8000  # Backend
netstat -ano | findstr :5173  # Frontend
```

### Restart Backend:
```bash
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload --host 0.0.0.0
```

### Restart Frontend:
```bash
cd frontend
npm run dev
```

### Restart Both (PowerShell Script):
```bash
.\start-project.ps1
```

---

## 📞 NEED HELP?

1. **Check TESTING_GUIDE.md** - Comprehensive troubleshooting
2. **Check Backend Logs** - Terminal running uvicorn
3. **Check Browser Console** - Press F12
4. **Check API Docs** - http://127.0.0.1:8000/docs
5. **Test with test-upload.html** - Simplest testing interface

---

## ✨ CURRENT STATUS

| Component | Status | URL |
|-----------|--------|-----|
| Backend | ✅ Running | http://127.0.0.1:8000 |
| Frontend | ✅ Running | http://127.0.0.1:5173 |
| API Key | ✅ Configured | In backend/.env |
| CORS | ✅ Configured | Allows frontend |
| Test Files | ✅ Available | test-project.zip |
| Test UI | ✅ Created | test-upload.html |

---

## 🎉 YOU'RE READY!

Everything is configured and running. Start testing with:

1. **Quick Test:** Open `test-upload.html` in browser
2. **Full Test:** Visit http://127.0.0.1:5173
3. **API Test:** Visit http://127.0.0.1:8000/docs

**Happy Testing! 🚀**

---

**Last Updated:** Services are currently running  
**Backend:** http://127.0.0.1:8000  
**Frontend:** http://127.0.0.1:5173  
**Status:** ✅ ALL SYSTEMS OPERATIONAL
