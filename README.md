# 🚌 Leh Transit — Bus & Shared Taxi Route Planner

A practical route planner for Leh, Ladakh's public transport. Find shared taxis, buses, routes, timings, and costs — information that's scattered across WhatsApp groups and word-of-mouth, now in one place.

> Built by a developer **from Ladakh** who knows which stand to go to and when.

---

## 🎯 Problem

Getting around Leh and greater Ladakh relies on shared taxis and infrequent buses. There's no centralized information source — tourists and locals rely on asking at taxi stands, WhatsApp groups, or hotel reception. Information is outdated, inconsistent, and hard to find.

## 💡 Solution

A searchable directory of all bus and shared taxi routes in Leh district with:
- Origin → Destination search
- Departure times and frequency
- Estimated costs
- Taxi stand locations
- Route maps and tips

---

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/nawangdorjay/leh-transit.git
cd leh-transit

# Install
pip install -r requirements.txt

# ── CLI ──
python main.py search "Leh" "Nubra"
python main.py list-routes
python main.py stands

# ── Web UI ──
streamlit run app.py
```

---

## 📊 Sample Output

```
🔍 Routes from Leh → Nubra Valley

  ┌─────────────┬───────────┬─────────┬─────────────┬──────────────────┐
  │ Type        │ Departs   │ Cost    │ Duration    │ Stand            │
  ├─────────────┼───────────┼─────────┼─────────────┼──────────────────┤
  │ Shared Taxi │ 6:00 AM   │ ₹700    │ 5-6 hours   │ Taxi Stand, Fort │
  │ Shared Taxi │ 7:00 AM   │ ₹700    │ 5-6 hours   │ Taxi Stand, Fort │
  │ Bus (HPTDC) │ 7:30 AM   │ ₹350    │ 6-7 hours   │ Bus Stand, Leh   │
  │ Shared Taxi │ 8:00 AM   │ ₹700    │ 5-6 hours   │ Taxi Stand, Fort │
  └─────────────┴───────────┴─────────┴─────────────┴──────────────────┘

  💡 Tips:
  • Shared taxis leave when full (6-7 passengers)
  • Book a day early during peak season (Jul-Aug)
  • Khardung La pass — carry water, don't rush
  • First taxi is best — fills fastest
```

---

## 📁 Project Structure

```
leh-transit/
├── main.py                 # CLI entry point
├── app.py                  # Streamlit web UI
├── transit/
│   ├── __init__.py
│   ├── routes.py           # Route search engine
│   ├── data_loader.py      # Load and query route data
│   └── stands.py           # Taxi/bus stand info
├── data/
│   ├── routes.json         # All routes (shared taxi + bus)
│   ├── stands.json         # Stand locations and details
│   └── tips.json           # Travel tips per route
├── tests/
│   └── test_transit.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🗺️ Routes Covered

| Route | Type | Cost | Duration |
|---|---|---|---|
| Leh → Nubra Valley | Shared Taxi / Bus | ₹350-700 | 5-7 hrs |
| Leh → Pangong Lake | Shared Taxi | ₹700-900 | 5-6 hrs |
| Leh → Tso Moriri | Shared Taxi | ₹800-1000 | 7-8 hrs |
| Leh → Kargil | Shared Taxi / Bus | ₹400-600 | 4-5 hrs |
| Leh → Srinagar | Shared Taxi / Bus | ₹1200-1800 | 2 days |
| Leh → Manali | Shared Taxi | ₹2500-3500 | 2 days |
| Leh → Hemis / Thiksey | Local bus / taxi | ₹30-100 | 30-45 min |
| Leh → Alchi / Lamayuru | Shared taxi | ₹200-400 | 2-3 hrs |

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit** — Web UI
- **Rich** — CLI output formatting
- **JSON** — Route and stand data (easy to update)

---

## 🤝 Contributing

**This data needs locals to keep it accurate.** If you're from Ladakh or have traveled there recently:

1. Check if timings/costs are still accurate
2. Add routes I've missed
3. Update stand locations
4. Submit a PR or open an issue

All data is in `data/` — just JSON files. No code knowledge needed to update routes.

---

## 🧑‍💻 About

Built by **Nawang Dorjay** — from Nubra Valley, Leh. This project exists because finding a shared taxi to Nubra at 6 AM shouldn't require a local contact or luck.

---

## 📜 License

MIT

---

## 🤖 AI-Assisted Development

This project was built with AI assistance as part of a transparent human-AI collaboration workflow. AI helped with code generation, structure, and documentation — while domain expertise, data accuracy, and architectural decisions were human-driven.

> **See [BUILDING.md](BUILDING.md) for full transparency on AI usage, roles, and workflow.**

---


