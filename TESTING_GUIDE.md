# 🧪 Testing Guide - AI Codebase Assistant

**Services Status Check:** Run this guide to verify everything works

---

## 🔧 Quick Service Status

### Check Services Running:
```bash
# Backend should be on: http://127.0.0.1:8000
# Frontend should be on: http://127.0.0.1:5173
```

### Test Links (Click to Open):

1. **Frontend Application:**  
   http://127.0.0.1:5173

2. **Backend Health Check:**  
   http://127.0.0.1:8000/health

3. **API Documentation (Swagger):**  
   http://127.0.0.1:8000/docs

4. **API Documentation (ReDoc):**  
   http://127.0.0.1:8000/redoc

---

## 🎯 Step-by-Step Testing

### Step 1: Verify Backend is Running

**Test URL:** http://127.0.0.1:8000/health

**Expected Response:**
```json
{
  "status": "healthy",
  "project": "AI Codebase Assistant",
  "environment": "development",
  "version": "1.0.0"
}
```

✅ If you see this, backend is working!

---

### Step 2: Test Upload Feature

1. **Open Frontend:** http://127.0.0.1:5173

2. **Navigate to Upload Page** (click "Upload" in sidebar)

3. **Upload Test ZIP:**
   - Use the `test-project.zip` file in the root directory
   - Or create a simple ZIP with a few code files

4. **Expected Behavior:**
   - File uploads successfully
   - You receive a `project_id` (UUID format)
   - Success message appears: "Upload successful"

**If Upload Fails with Network Error:**
- Check backend is running: http://127.0.0.1:8000/health
- Check frontend .env has correct API URL
- Check browser console for errors (F12)

---

### Step 3: Test Scan Feature

**Using API Documentation:**

1. Go to: http://127.0.0.1:8000/docs

2. Find `/scan/{project_id}` endpoint

3. Click "Try it out"

4. Enter your `project_id` from upload

5. Click "Execute"

**Expected Response:**
```json
{
  "status": "success",
  "project_id": "your-uuid-here",
  "total_folders_scanned": 1,
  "total_files": 3,
  "supported_files": 3,
  "ignored_files": 0,
  "language_distribution": {
    "Python": 2,
    "Markdown": 1
  }
}
```

---

### Step 4: Test Index Feature

**Using API Documentation:**

1. Go to: http://127.0.0.1:8000/docs

2. Find `/index/{project_id}` endpoint

3. Click "Try it out"

4. Enter your `project_id`

5. Click "Execute"

6. **Wait 30-60 seconds** (generating embeddings takes time)

**Expected Response:**
```json
{
  "status": "success",
  "project_id": "your-uuid-here",
  "files_processed": 3,
  "chunks_created": 15,
  "embeddings_generated": 15,
  "stored_in_vector_db": 15,
  "collection": "codebase_chunks"
}
```

---

### Step 5: Test Chat Feature

**Using API Documentation:**

1. Go to: http://127.0.0.1:8000/docs

2. Find `/chat` endpoint

3. Click "Try it out"

4. Enter request body:
```json
{
  "project_id": "your-uuid-here",
  "question": "What does the main.py file do?"
}
```

5. Click "Execute"

**Expected Response:**
```json
{
  "status": "success",
  "answer": "The main.py file contains...",
  "sources": [
    {
      "file": "main.py",
      "language": "Python",
      "start_line": 1,
      "end_line": 15
    }
  ],
  "retrieved_chunks": 3,
  "confidence": "high"
}
```

**If Chat Doesn't Work:**
- Check GEMINI_API_KEY is set in backend/.env
- Check you indexed the project first
- Check backend logs for errors

---

## 🐛 Common Issues & Fixes

### Issue 1: "Network Error" on Upload

**Cause:** Backend not accessible or CORS issue

**Fix:**
1. Verify backend is running: http://127.0.0.1:8000/health
2. Check frontend/.env has: `VITE_API_BASE_URL=http://127.0.0.1:8000`
3. Restart both services

**Quick Fix Commands:**
```bash
# Stop services (Ctrl+C in terminals)
# Restart backend
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload --host 0.0.0.0

# Restart frontend (new terminal)
cd frontend
npm run dev
```

---

### Issue 2: Chat Returns No Answer

**Possible Causes:**
1. Project not indexed
2. GEMINI_API_KEY missing or invalid
3. Question too vague

**Fix:**
1. **Check indexing:** Run scan and index endpoints first
2. **Verify API Key:** 
   - Open `backend/.env`
   - Ensure `GEMINI_API_KEY=your_actual_key` is set
   - Get key from: https://makersuite.google.com/app/apikey
3. **Restart backend** after changing .env

---

### Issue 3: Files Not Being Scanned

**Cause:** Project ID is wrong or files are in ignored directories

**Fix:**
1. Use the exact `project_id` returned from upload
2. Check `backend/app/uploads/{project_id}/` folder exists
3. Ensure files aren't in ignored directories (node_modules, .git, etc.)

---

### Issue 4: Backend Won't Start

**Error:** "ModuleNotFoundError"

**Fix:**
```bash
cd backend
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Error:** "Port 8000 already in use"

**Fix:**
```bash
# Find and kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <process_id> /F

# Or use different port
uvicorn app.main:app --reload --port 8001
```

---

### Issue 5: Frontend Shows Blank Page

**Fix:**
```bash
cd frontend
rm -rf node_modules
npm install
npm run dev
```

---

## 🧪 Complete Test Workflow

### Full End-to-End Test:

1. **Start Services:**
   - Backend: `cd backend && .\venv\Scripts\Activate.ps1 && python -m uvicorn app.main:app --reload`
   - Frontend: `cd frontend && npm run dev`

2. **Open Frontend:** http://127.0.0.1:5173

3. **Upload Project:**
   - Go to Upload page
   - Upload `test-project.zip`
   - Note the `project_id`

4. **Scan Project:**
   - Use Swagger UI: http://127.0.0.1:8000/docs
   - POST `/scan/{project_id}`
   - Verify response shows files

5. **Index Project:**
   - POST `/index/{project_id}`
   - Wait for completion (~30-60 seconds)
   - Verify chunks created

6. **Chat with Project:**
   - Go to Chat page in frontend
   - Select your project
   - Ask: "What does this code do?"
   - Verify answer appears with sources

✅ **If all steps work, your application is fully functional!**

---

## 📊 Testing Checklist

- [ ] Backend health endpoint responds
- [ ] Frontend loads at http://127.0.0.1:5173
- [ ] Can upload ZIP file successfully
- [ ] Scan returns file statistics
- [ ] Index creates embeddings
- [ ] Chat returns AI-generated answers
- [ ] Sources are cited with file references
- [ ] No CORS errors in browser console
- [ ] Swagger UI accessible at http://127.0.0.1:8000/docs

---

## 🔗 Quick Reference Links

### Application URLs:
- **Frontend:** http://127.0.0.1:5173
- **Backend Health:** http://127.0.0.1:8000/health
- **API Docs:** http://127.0.0.1:8000/docs

### Admin/Config URLs:
- **Backend .env:** `backend/.env`
- **Frontend .env:** `frontend/.env`
- **Uploads Folder:** `backend/app/uploads/`
- **Vector DB:** `backend/app/vector_db/`

### External Resources:
- **Get Gemini API Key:** https://makersuite.google.com/app/apikey
- **GitHub Repo:** https://github.com/kandalamadhucharan00-cyber/AI-Codebase-Assistant

---

## 💡 Pro Tips

### Tip 1: Use Swagger UI for Quick Testing
The Swagger UI at http://127.0.0.1:8000/docs is the fastest way to test all endpoints without writing code.

### Tip 2: Check Backend Logs
Backend logs show detailed information about what's happening. Watch the terminal running uvicorn.

### Tip 3: Browser DevTools
Press F12 in browser to see network requests and console errors. Very helpful for debugging.

### Tip 4: Test with Small Projects First
Start with small test projects (few files) to ensure everything works before uploading large codebases.

### Tip 5: Clear Vector DB If Needed
If indexing seems broken, you can delete `backend/app/vector_db/*` (except `__init__.py`) and re-index.

---

## 🆘 Still Having Issues?

1. **Check Process Status:**
   - Backend terminal should show "Application startup complete"
   - Frontend terminal should show "ready in XXX ms"

2. **Verify File Permissions:**
   - Ensure `backend/app/uploads/` is writable
   - Ensure `backend/app/vector_db/` is writable

3. **Check Python Version:**
   ```bash
   python --version  # Should be 3.11 or higher
   ```

4. **Check Node Version:**
   ```bash
   node --version  # Should be 16 or higher
   ```

5. **Restart Everything:**
   ```bash
   # Stop all services (Ctrl+C)
   # Kill any lingering processes
   # Restart from scratch
   ```

---

## ✅ Success Indicators

Your application is working correctly when:

1. ✅ Health endpoint returns "healthy"
2. ✅ Upload returns project_id
3. ✅ Scan returns file statistics
4. ✅ Index creates embeddings without errors
5. ✅ Chat returns AI-generated answers with sources
6. ✅ No network errors in browser console
7. ✅ Backend logs show no errors
8. ✅ Frontend displays data properly

---

**Happy Testing! 🚀**

If everything works, your AI Codebase Assistant is production-ready!
