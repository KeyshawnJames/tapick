# Tàpick

A seamless product return service connecting customers, drivers, and retailers.

## Structure

- `mobile/` — React Native (Expo) app for customers and drivers
- `backend/` — FastAPI backend (Python)
- `shared/` — Shared types and constants

## Getting started

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Mobile
```bash
cd mobile
npm install
npx expo start
```
