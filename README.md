# Currency Converter - Simple Deployment

## Features
- ✅ Real-time Currency Conversion
- ✅ Purchasing Power Parity (PPP) Analysis  
- ✅ Exchange Rate Trend Analysis
- ✅ 10+ Currencies Support
- ✅ 9 Countries PPP Data

## Quick Deploy

### Backend (API)
Deploy to **Render** or **Railway**:
1. Connect your GitHub repo
2. Set root directory to `backend`
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Port: 5000

### Frontend (Web App)
Deploy to **Streamlit Cloud**:
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Connect GitHub repo
3. Set main file path: `frontend/app.py`
4. Add environment variable: `BACKEND_URL=https://your-backend-url.com`

## Local Development

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Backend runs on: http://localhost:5000

### Frontend  
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```
Frontend runs on: http://localhost:8501

## API Endpoints
- `GET /currencies` - List all currencies
- `GET /convert?from=USD&to=INR&amount=100` - Convert currency
- `GET /ppp?amount=100&country=India` - PPP analysis
- `GET /trend?from=USD&to=INR` - Trend analysis
- `GET /health` - Service health

## Environment Variables
- `BACKEND_URL` - Backend API URL (for frontend)
- `PORT` - Server port (for backend)

## Supported Platforms
- **Render** (Backend)
- **Railway** (Backend) 
- **Streamlit Cloud** (Frontend)
- **Vercel** (Frontend with custom setup)