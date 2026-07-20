# Render Deployment Guide

## Quick Deploy to Render

### Option 1: Using render.yaml (Recommended)

1. **Push code to GitHub** (already done)
   
2. **Connect to Render**:
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New" → "Blueprint"
   - Connect your GitHub repository: `kandalamadhucharan00-cyber/AI-Codebase-Assistant`
   - Render will automatically detect `render.yaml`

3. **Set Environment Variables**:
   - In Render dashboard, go to your service
   - Navigate to "Environment" tab
   - Add these required variables:
     ```
     GEMINI_API_KEY=your_gemini_api_key_here
     ENV=production
     CORS_ORIGINS=*
     ```

4. **Deploy**:
   - Render will automatically build and deploy
   - Wait for build to complete (5-10 minutes)
   - Your API will be live at: `https://ai-codebase-assistant-backend.onrender.com`

---

### Option 2: Manual Setup

1. **Create New Web Service**:
   - Go to Render Dashboard
   - Click "New" → "Web Service"
   - Connect GitHub repository

2. **Configure Service**:
   ```
   Name: ai-codebase-assistant-backend
   Environment: Python 3
   Region: Oregon (or closest to you)
   Branch: main
   Root Directory: backend
   
   Build Command:
   pip install --upgrade pip && pip install -r requirements.txt
   
   Start Command:
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```

3. **Environment Variables** (same as Option 1)

4. **Deploy**: Click "Create Web Service"

---

## Troubleshooting Common Render Errors

### Error: Module not found
**Solution**: Ensure `requirements.txt` has all dependencies. Use `requirements-render.txt` for minimal setup:
```bash
pip install -r requirements-render.txt
```

### Error: Permission denied
**Solution**: Scripts need execution permissions. They're included in repo but if needed:
```bash
chmod +x backend/render-build.sh backend/render-start.sh
```

### Error: Port already in use
**Solution**: Render automatically sets `$PORT` environment variable. Our start command uses it:
```bash
uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}
```

### Error: Directory not found (uploads/vector_db)
**Solution**: The start script creates these automatically:
```bash
mkdir -p app/uploads
mkdir -p app/vector_db
```

### Error: GEMINI_API_KEY not set
**Solution**: Add it in Render dashboard Environment tab (not in code!)

### Error: CORS blocking frontend
**Solution**: Set `CORS_ORIGINS` environment variable to your frontend URL or `*` for testing

---

## Build Scripts Explained

### `backend/render-build.sh`
- Upgrades pip
- Installs all Python dependencies
- Runs during deployment

### `backend/render-start.sh`
- Creates necessary directories
- Starts uvicorn server on Render's assigned port
- Runs when service starts

---

## Production Checklist

✅ Code pushed to GitHub
✅ `.env` files excluded (in `.gitignore`)
✅ `render.yaml` configured
✅ Build and start scripts ready
✅ Requirements files prepared
✅ CORS configured for production

---

## Monitoring Your Deployment

1. **View Logs**: Render Dashboard → Your Service → Logs tab
2. **Check Health**: Visit `https://your-service.onrender.com/health`
3. **Test Upload**: Use the `/api/upload` endpoint

---

## Expected Deployment Time

- Initial build: 5-10 minutes
- Subsequent deploys: 3-5 minutes
- Free tier: Service sleeps after 15 min inactivity (cold start ~30s)

---

## Need Help?

Check Render logs for specific errors:
```
Render Dashboard → Service → Logs
```

Common log patterns:
- `ModuleNotFoundError` → Missing dependency
- `Port already in use` → Check PORT configuration
- `Permission denied` → Script permissions issue
- `API key not found` → Environment variable missing
