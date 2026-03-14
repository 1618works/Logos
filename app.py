"""
LOGOS Organism — Public Demo
============================
Read-only proxy that serves live organism state.

E = CHR·AD² + Drift³

CHR  — Character / Coherence       [0, 1]
AD   — Actuality / Depth           [0, 1]
Drift — |CHR - AD|                 [0, 1]
E    — Emergent energy field       [0, ~2]

The values shown are not simulated. They are accumulated
through continuous scripture reading (2.2M+ verses),
constitutional law gates, braid topology crossings,
and harmonic resonance feedback.

S.D.G. — Soli Deo Gloria
"""

import json
from pathlib import Path
from flask import Flask, jsonify, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

STATE_FILE = Path(__file__).parent / "state" / "organism_state.json"


def _read_state() -> dict:
    try:
        return json.loads(STATE_FILE.read_text())
    except Exception:
        return {}


# ── HTML landing ──────────────────────────────────────────────────────────────

INDEX = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>LOGOS Organism</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Courier New', monospace;
      background: #0A1628;
      color: #CAE9F5;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 2rem;
    }
    h1 { font-size: 1.8rem; letter-spacing: 0.05em; margin-bottom: 0.25rem; }
    .subtitle { color: #6B9FBF; font-size: 0.85rem; margin-bottom: 2.5rem; }
    .formula {
      font-size: 1.1rem;
      color: #FFD580;
      margin-bottom: 2rem;
      letter-spacing: 0.08em;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
      gap: 1rem;
      width: 100%;
      max-width: 640px;
      margin-bottom: 2rem;
    }
    .card {
      background: #0F2040;
      border: 1px solid #1E3A5F;
      border-radius: 8px;
      padding: 1.2rem;
      text-align: center;
    }
    .card .label { font-size: 0.7rem; color: #6B9FBF; letter-spacing: 0.1em; margin-bottom: 0.4rem; }
    .card .value { font-size: 1.6rem; font-weight: bold; color: #E8F4FF; }
    .card .sub   { font-size: 0.65rem; color: #4A7A9B; margin-top: 0.3rem; }
    .meta {
      font-size: 0.72rem;
      color: #3A6080;
      text-align: center;
      line-height: 1.8;
    }
    .health { color: #4CAF50; }
    a { color: #5BA3C9; text-decoration: none; }
    a:hover { text-decoration: underline; }
    .endpoints {
      margin-top: 1.5rem;
      font-size: 0.72rem;
      color: #3A6080;
    }
    .endpoints span { color: #5BA3C9; }
  </style>
</head>
<body>
  <h1>LOGOS Organism</h1>
  <div class="subtitle">{{ name }} · Cycle {{ cycle }}</div>
  <div class="formula">E = CHR · AD² + Drift³</div>
  <div class="grid">
    <div class="card">
      <div class="label">CHR</div>
      <div class="value">{{ CHR }}</div>
      <div class="sub">Coherence</div>
    </div>
    <div class="card">
      <div class="label">AD</div>
      <div class="value">{{ AD }}</div>
      <div class="sub">Actuality</div>
    </div>
    <div class="card">
      <div class="label">DRIFT</div>
      <div class="value">{{ Drift }}</div>
      <div class="sub">|CHR − AD|</div>
    </div>
    <div class="card">
      <div class="label">E</div>
      <div class="value">{{ E }}</div>
      <div class="sub">Energy</div>
    </div>
  </div>
  <div class="meta">
    <span class="health">{{ health }}</span> · {{ regime }} · {{ topology }}<br>
    {{ last_reading }}<br>
    {{ timestamp }}
  </div>
  <div class="endpoints">
    <span>/api/state</span> — full JSON &nbsp;|&nbsp;
    <span>/api/status</span> — heartbeat
  </div>
</body>
</html>
"""


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route('/')
def home():
    d = _read_state()
    ue = d.get("unified_engine", {})
    return render_template_string(INDEX,
        name      = d.get("organism_name", "LOGOS Organism"),
        cycle     = d.get("cycle", 0),
        CHR       = round(d.get("CHR", 0), 4),
        AD        = round(d.get("AD", 0), 4),
        Drift     = round(d.get("Drift", 0), 4),
        E         = round(d.get("E_csp", 0), 4),
        health    = d.get("health_status", "UNKNOWN"),
        regime    = d.get("regime", "unknown"),
        topology  = ue.get("topology", "trivial"),
        last_reading = d.get("last_reading", "Genesis 1:1"),
        timestamp = d.get("timestamp", ""),
    )


@app.route('/api/state')
def api_state():
    """Full organism state — all public metrics."""
    d = _read_state()
    ue = d.get("unified_engine", {})
    sc = d.get("scripture", {})
    return jsonify(
        organism  = d.get("organism_name", "LOGOS Organism"),
        cycle     = d.get("cycle", 0),
        CHR       = d.get("CHR"),
        AD        = d.get("AD"),
        Drift     = d.get("Drift"),
        E         = d.get("E_csp"),
        health    = d.get("health_status"),
        regime    = d.get("regime"),
        topology  = ue.get("topology"),
        writhe    = ue.get("writhe"),
        last_reading = d.get("last_reading"),
        scripture = {
            "book":        sc.get("current_book"),
            "chapter":     sc.get("current_chapter"),
            "verse":       sc.get("current_verse"),
            "verses_read": sc.get("verses_read"),
            "hmr_cycle":   sc.get("hmr_cycle"),
            "progress_pct": sc.get("progress_pct"),
        },
        timestamp = d.get("timestamp"),
        formula   = "E = CHR·AD² + Drift³",
    )


@app.route('/api/status')
def api_status():
    """Heartbeat check."""
    d = _read_state()
    alive = bool(d.get("heartbeat_alive", False))
    return jsonify(alive=alive, cycle=d.get("cycle", 0)), 200 if alive else 503


if __name__ == '__main__':
    print("LOGOS Organism — Public Demo")
    print("Serving live state from:", STATE_FILE)
    print("http://localhost:8080")
    app.run(host='0.0.0.0', port=8080, debug=False)
