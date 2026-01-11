# Deploy to GitHub & Render

## 1. Push to GitHub
```bash
git init
git add .
git commit -m "Currency converter app ready"
git branch -M main
git remote add origin https://github.com/snehvardhan275/Currency_converter_app.git
git push -u origin main
```

## 2. Deploy Backend to Render
- Connect GitHub repo: `https://github.com/snehvardhan275/Currency_converter_app`
- Root Directory: `backend`
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Port: 5000

## 3. Deploy Frontend to Streamlit Cloud
- Go to: https://share.streamlit.io
- Connect repo: `snehvardhan275/Currency_converter_app`
- Main file: `frontend/app.py`
- Environment variable: `BACKEND_URL=https://your-render-backend-url.com`

Your app is ready with security fixes applied!