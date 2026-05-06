from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from pyhafas import HafasClient
from pyhafas.profile import VSNProfile

from datetime import datetime, timedelta
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

client = HafasClient(VSNProfile())

STATIONS = {
    "Schlägerstraße": "Schlaegerstraße",
    "Marienstraße": "Marienstraße Hannover",
    "Aegi": "Aegidientorplatz"
}

OUTBOUND_KEYWORDS = [
    "Laatzen",
    "Sarstedt",
    "Gleidingen",
    "Peiner Straße",
    "Messe/Nord"
]

TRANSFER_TIME = timedelta(minutes=5)
TRANSFER_WINDOW = timedelta(minutes=6)


# -----------------------------
# FETCH DEPARTURES
# -----------------------------

def fetch(station_query: str):
    loc = client.locations(station_query)[0]

    deps = client.departures(
        loc,
        date=datetime.now() - timedelta(minutes=20),
        duration=40
    )

    result = []
    now = datetime.now().astimezone()
    for d in deps:
        delay_min = int(d.delay.total_seconds() / 60) if d.delay else 0

        if not d.cancelled and d.dateTime + timedelta(minutes=delay_min) >= now:
            result.append({
                "line": d.name,
                "direction": d.direction,
                "time": d.dateTime.isoformat(),
                "delay": delay_min
            })

    return result


# -----------------------------
# TRANSFER COMPUTATION
# -----------------------------

def is_outbound(direction: str) -> bool:
    direction = direction.lower()
    return any(k.lower() in direction for k in OUTBOUND_KEYWORDS)

def compute_transfers(sl, aegi):

    results = []
    aegi_sorted = sorted(aegi, key=lambda x: x["time"])

    sl_lines = {s["line"] for s in sl}

    for s in sl:

        # -----------------------------
        # FILTER: outbound → no transfers
        # -----------------------------
        if is_outbound(s["direction"]):
            results.append({
                "from": s,
                "arrival": None,
                "connections": []
            })
            continue

        start = datetime.fromisoformat(s["time"])
        start += timedelta(minutes=s["delay"])

        arrival_aegi = start + TRANSFER_TIME

        candidates = []

        for a in aegi_sorted:

            if a["line"] in sl_lines:
                continue

            dep = datetime.fromisoformat(a["time"])
            dep += timedelta(minutes=a["delay"])

            wait = (dep - arrival_aegi).total_seconds() / 60

            if 0 <= wait <= TRANSFER_WINDOW.total_seconds() / 60:

                candidates.append({
                    "line": a["line"],
                    "direction": a["direction"],
                    "departure": dep.isoformat(),
                    "departure_delay": a["delay"],
                    "wait": round(wait, 1)
                })

        results.append({
            "from": s,
            "arrival": arrival_aegi.isoformat(),
            "connections": candidates[:2]
        })

    return results


# -----------------------------
# API
# -----------------------------

@app.get("/data")
def data():

    sl = fetch(STATIONS["Schlägerstraße"])
    ma = fetch(STATIONS["Marienstraße"])
    ae = fetch(STATIONS["Aegi"])

    sl_comp = compute_transfers(sl, ae)

    # ✅ FIXED SORTING (correct time + delay)
    sl_comp = sorted(
        sl_comp,
        key=lambda x: datetime.fromisoformat(x["from"]["time"]) + timedelta(minutes=x["from"]["delay"])
    )

    ma = sorted(
        ma,
        key=lambda x: datetime.fromisoformat(x["time"]) + timedelta(minutes=x["delay"])
    )

    return {
        "schlaeger": sl_comp,
        "marien": ma
    }


@app.get("/")
def home():
    return FileResponse(os.path.join(BASE_DIR, "static", "index.html"))