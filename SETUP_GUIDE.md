# DeepGuard AI — Setup & Run Guide

## 📁 Folder Structure

```
Deepfake Project/
├── backend/
│   ├── app.py              ← Flask entry point (run this!)
│   ├── config.py           ← App configuration
│   ├── requirements.txt    ← Python dependencies
│   ├── deepfake_db.sqlite  ← Auto-created on first run
│   ├── uploads/            ← Temp upload storage (auto-cleaned)
│   ├── reports/            ← PDF reports
│   ├── ai/
│   │   ├── __init__.py
│   │   ├── image_detector.py   ← FFT + ELA + noise analysis
│   │   ├── video_detector.py   ← OpenCV frame extraction
│   │   └── audio_detector.py   ← MFCC + spectral analysis
│   ├── routes/
│   │   ├── auth.py        ← /api/auth/login, /register
│   │   ├── upload.py      ← /api/upload
│   │   ├── analyze.py     ← /api/analyze
│   │   ├── results.py     ← /api/results/<id>
│   │   └── history.py     ← /api/history
│   └── utils/
│       ├── db.py           ← SQLite schema
│       ├── security.py     ← Validation, JWT, hashing
│       └── pdf_generator.py ← PDF reports
└── frontend/
    ├── index.html          ← Home page
    ├── upload.html         ← Upload & detect
    ├── result.html         ← Results + gauge + charts
    ├── dashboard.html      ← History + analytics
    ├── login.html          ← Login / Register
    ├── css/
    │   ├── main.css        ← Design system
    │   └── animations.css  ← All keyframes
    ├── js/
    │   ├── main.js         ← Global utilities
    │   ├── upload.js       ← Drag & drop + pipeline
    │   ├── result.js       ← Gauge + Chart.js
    │   ├── dashboard.js    ← History + stats
    │   └── auth.js         ← Login/register
    └── assets/
        └── logo.png        ← Platform logo
```

---

## ⚙️ Step-by-Step Setup

### Prerequisites
- Python 3.9+ installed
- `pip` available in terminal

---

### Step 1 — Install Python Dependencies

Open a terminal/PowerShell in the `backend/` folder:

```powershell
cd "C:\Users\Jaspreet\OneDrive\Desktop\Deepfake Project\backend"
pip install -r requirements.txt
```

This installs:
- `flask`, `flask-cors`, `werkzeug`
- `Pillow`, `numpy`, `opencv-python-headless`
- `librosa`, `reportlab`

---

### Step 2 — Run the Server

```powershell
cd "C:\Users\Jaspreet\OneDrive\Desktop\Deepfake Project\backend"
python app.py
```

Expected output:
```
╔══════════════════════════════════════════════════╗
║        DeepGuard AI - Detection Platform         ║
║        Starting server on port 5000...           ║
╚══════════════════════════════════════════════════╝

[DB] Schema initialized successfully.
 * Running on http://127.0.0.1:5000
```

---

### Step 3 — Open the Platform

Open your browser and go to:
```
http://127.0.0.1:5000
```

That's it! The Flask server serves both the API and the frontend.

---

## 🔑 Default Admin Credentials

| Field    | Value      |
|----------|------------|
| Username | `admin`    |
| Password | `admin123` |

---

## 🌐 API Endpoints

| Method | Endpoint                    | Description                |
|--------|-----------------------------|----------------------------|
| POST   | `/api/auth/register`        | Create new account         |
| POST   | `/api/auth/login`           | Login + get JWT token      |
| GET    | `/api/auth/verify`          | Verify JWT token           |
| GET    | `/api/auth/stats`           | Admin: platform stats      |
| POST   | `/api/upload`               | Upload a media file        |
| POST   | `/api/analyze`              | Run AI detection           |
| GET    | `/api/results/<media_id>`   | Fetch detection result     |
| GET    | `/api/results/<id>/pdf`     | Download PDF report        |
| GET    | `/api/history`              | Paginated upload history   |
| DELETE | `/api/history/<media_id>`   | Delete a history entry     |
| GET    | `/api/health`               | Health check               |

---

## 🧠 AI Detection Methods

### Image Detection (10 metrics)

#### Original Techniques
1. **DCT Coefficient Analysis** — GAN fingerprints in DCT frequency domain
2. **SRM Noise Residual** — Steganalysis Rich Model filter-based noise analysis
3. **ELA / Compression Artifacts** — Measures re-compression error level differences
4. **Blend Boundary Detection** — Detects abrupt texture changes at face boundaries
5. **Color Smoothness** — Analyzes GAN over-smoothing in RGB channels
6. **Radial Frequency Spectrum** — Periodic FFT artifacts from up-sampling layers
7. **Sharpness Mismatch** — Face vs. background Laplacian variance difference

#### 🆕 Advanced Techniques
8. **PRNU Camera Fingerprint** — Sensor noise pattern analysis; real cameras leave unique noise fingerprints that GAN images lack (Lukas, Fridrich, Goljan 2006)
9. **Facial Landmark Geometry** — Detects face-swap warping distortions in symmetry, proportions, eye positioning, and contour regularity (Li et al. 2018)
10. **Wavelet Texture Decomposition** — Multi-level Haar wavelet energy analysis; GANs show characteristic energy drops in high-frequency sub-bands (Wolter et al. 2022)

### Video Detection (4 analysis layers)
- Extracts 12 evenly-spaced frames using OpenCV
- Runs the full 10-metric image detector on each frame
- Optical flow analysis for motion inconsistency detection
- **🆕 Inter-frame Face-Warp Consistency** — Tracks face position, size, and aspect ratio across frames; deepfake face-swap pipelines cause geometry jitter (Rossler et al. 2019)
- **🆕 rPPG Physiological Pulse Signal** — Extracts remote photoplethysmography (blood pulse) from forehead green channel; real faces show cardiac periodicity, deepfakes produce noise (Hernandez-Ortega et al. 2020)

### Audio Detection (6 metrics)

#### Original Techniques
1. **MFCC Analysis** — High-order MFCC smoothness detection (TTS artifact)
2. **Spectral Analysis** — Centroid + bandwidth variance
3. **Pitch Analysis** — F0 pitch smoothness via pyin()
4. **ZCR Analysis** — Zero-crossing rate uniformity
5. **Phase Discontinuity** — Concatenative TTS artifacts in phase

#### 🆕 Advanced Technique
6. **Formant Trajectory Analysis** — LPC-based formant tracking (F1-F4 vocal resonances); TTS systems produce unnaturally smooth formant transitions (Sahidullah et al. 2023)

---

## 📊 Verdict Scale

| Confidence | Verdict    | Meaning                        |
|------------|------------|--------------------------------|
| 0 – 39%    | Real       | Likely authentic media         |
| 40 – 69%   | Suspicious | Possible manipulation detected |
| 70 – 100%  | Deepfake   | High probability of AI fake    |

---

## 🔐 Security Features

- ✅ JWT authentication (24hr expiry)
- ✅ Magic byte validation (file content vs extension)
- ✅ SHA-256 password hashing
- ✅ File type whitelist (image/video/audio only)
- ✅ Max file size: 50MB
- ✅ Temp file deletion after analysis
- ✅ CORS configured for localhost development

---

## 🔧 Troubleshooting

**librosa not found / audio detection fails:**
```powershell
pip install librosa soundfile
```

**reportlab not found / PDF fails (falls back to .txt):**
```powershell
pip install reportlab
```

**OpenCV import error:**
```powershell
pip install opencv-python-headless
```

**Port 5000 already in use:**
Edit `app.py` last line, change `port=5000` to `port=5001`.

---

## 🚀 Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| Frontend  | HTML5, CSS3, Vanilla JavaScript     |
| Backend   | Python Flask + Flask-CORS           |
| Database  | SQLite (via stdlib sqlite3)         |
| AI/ML     | NumPy, OpenCV, librosa, Pillow      |
| Charts    | Chart.js 4.4 (CDN)                  |
| PDF       | reportlab                           |
| Auth      | SHA-256 hashing + custom JWT        |
| Fonts     | Inter, Space Grotesk (Google Fonts) |
