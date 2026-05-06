# Departure Board Backend (FastAPI + pyHAFAS)

This repository provides a backend service that aggregates and processes public transport departure data for Hannover (VSN region) using pyHAFAS.

---

## 🧠 Overview

This system exposes a REST API that:

- Fetches live departure data via pyHAFAS
- Computes delays and adjusted departure times
- Calculates transfer connections between stations
- Returns structured JSON data

It is designed as a standalone backend service.

---

## 🚀 Features

- Live public transport departures (VSN / Hannover region)
- Delay-aware time computation
- Transfer connection calculation (e.g., Schlägerstraße → Aegi)
- Filtered and structured JSON output
- Lightweight FastAPI service

---

## 📦 Installation

python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt

---

## ▶️ Run server

uvicorn app:app --host 0.0.0.0 --port 8000

---

## 🌐 API

### GET /data

Returns structured departure and transfer data:

{
  "schlaeger": [
    {
      "from": {
        "line": "StB 8",
        "direction": "Messe/Nord",
        "time": "2026-01-01T12:00:00",
        "delay": 2
      },
      "arrival": "2026-01-01T12:10:00",
      "connections": [
        {
          "line": "StB 1",
          "direction": "Langenhagen",
          "departure": "2026-01-01T12:15:00",
          "departure_delay": 1,
          "wait": 3.2
        }
      ]
    }
  ],
  "marien": []
}

---

## ⚙️ Configuration

Station mapping is defined in app.py:

STATIONS = {
    "Schlägerstraße": "Schlaegerstraße",
    "Marienstraße": "Marienstraße Hannover",
    "Aegi": "Aegidientorplatz"
}

---

## ⏱ Logic

The backend performs:

- Real-time departure fetching
- Delay correction
- Transfer time estimation
- Connection filtering within a configurable time window

---

## 🧪 Notes

- Requires network access to HAFAS/VSN data sources
- Data quality depends on upstream transport provider
- Intended for local or self-hosted deployments

---

## 🛠 Tech Stack

- FastAPI
- pyHAFAS (VSN profile)
- Python 3.10+
