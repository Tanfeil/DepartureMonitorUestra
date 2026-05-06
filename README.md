\# Departure Board Backend (FastAPI + pyHAFAS)



This repository provides a backend service that aggregates and processes public transport departure data for Hannover (VSN region) using pyHAFAS.



\---



\## 🧠 Overview



This system exposes a REST API that:



\- Fetches live departure data via pyHAFAS

\- Computes delays and adjusted departure times

\- Calculates transfer connections between stations

\- Returns structured JSON data



It is designed as a standalone backend service.



\---



\## 🚀 Features



\- Live public transport departures (VSN / Hannover region)

\- Delay-aware time computation

\- Transfer connection calculation (e.g., Schlägerstraße → Aegi)

\- Filtered and structured JSON output

\- Lightweight FastAPI service



\---



\## 📦 Installation



python -m venv venv  

source venv/bin/activate   # Linux / Mac  

venv\\Scripts\\activate      # Windows  



pip install -r requirements.txt  



\---



\## ▶️ Run server



uvicorn app:app --host 0.0.0.0 --port 8000  



\---



\## 🌐 API



\### GET /data



Returns structured departure and transfer data:



{

&#x20; "schlaeger": \[

&#x20;   {

&#x20;     "from": {

&#x20;       "line": "StB 8",

&#x20;       "direction": "Messe/Nord",

&#x20;       "time": "2026-01-01T12:00:00",

&#x20;       "delay": 2

&#x20;     },

&#x20;     "arrival": "2026-01-01T12:10:00",

&#x20;     "connections": \[

&#x20;       {

&#x20;         "line": "StB 1",

&#x20;         "direction": "Langenhagen",

&#x20;         "departure": "2026-01-01T12:15:00",

&#x20;         "departure\_delay": 1,

&#x20;         "wait": 3.2

&#x20;       }

&#x20;     ]

&#x20;   }

&#x20; ],

&#x20; "marien": \[]

}



\---



\## ⚙️ Configuration



Station mapping is defined in app.py:



STATIONS = {

&#x20;   "Schlägerstraße": "Schlaegerstraße",

&#x20;   "Marienstraße": "Marienstraße Hannover",

&#x20;   "Aegi": "Aegidientorplatz"

}



\---



\## ⏱ Logic



The backend performs:



\- Real-time departure fetching

\- Delay correction

\- Transfer time estimation

\- Connection filtering within a configurable time window



\---



\## 🧪 Notes



\- Requires network access to HAFAS/VSN data sources

\- Data quality depends on upstream transport provider

\- Intended for local or self-hosted deployments



\---



\## 🛠 Tech Stack



\- FastAPI

\- pyHAFAS (VSN profile)

\- Python 3.10+

