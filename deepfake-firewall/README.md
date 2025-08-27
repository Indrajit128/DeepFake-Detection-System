# TrustChain Deepfake Firewall

## Project Structure
```
deepfake-firewall/
├── backend/
│   ├── main.py (FastAPI)
│   ├── detector.py
│   ├── video_utils.py
│   ├── image_utils.py
│   └── model_weights/
│       └── xceptionnet.pth
├── frontend/
│   ├── App.js (React)
│   └── UploadForm.jsx
├── database/
│   └── mongo_models.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## Description
TrustChain is a plug-and-play deepfake detection firewall leveraging hybrid AI models, multimodal analysis, and a user-friendly dashboard. It supports real-time media uploads, detection, and metadata logging.

## Setup
- Install dependencies: `pip install -r requirements.txt`
- Start backend: `uvicorn backend.main:app --reload`
- Start frontend: (React app)
- MongoDB required for metadata logging
- Docker support included
