"""
Leh Transit — Streamlit Web Interface
Search bus and shared taxi routes in Leh, Ladakh.
"""

import streamlit as st
import json

from transit.routes import (
    search_routes, search_destination, list_all_routes,
    get_route_by_id, format_route_short,
)
from transit.stands import list_stands


# ── Page Config ────────────────────────────────────────────────────

st.set_page_config(
    page_title="Leh Transit 🚌",
    page_icon="🚌",
    layout="centered",
)


# ── Header ─────────────────────────────────────────────────────────

st.title("🚌 Leh Transit")
st.caption("Bus & Shared Taxi Route Planner for Leh, Ladakh")


# ── Search ─────────────────────────────────────────────────────────

col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    origin = st.text_input("From", value="Leh", placeholder="e.g., Leh")

with col2:
    destination = st.text_input("To", placeholder="e.g., Nubra Valley")

with col3:
    st.write("")
    st.write("")
    search_btn = st.button("🔍 Search", use_container_width=True)


# ── Quick Buttons ──────────────────────────────────────────────────

st.markdown("**Popular routes:**")
route_cols = st.columns(5)
popular = [
    ("🏔️ Nubra", "Leh", "Nubra Valley"),
    ("🌊 Pangong", "Leh", "Pangong Lake"),
    ("🕌 Kargil", "Leh", "Kargil"),
    ("🏔️ Tso Moriri", "Leh", "Tso Moriri"),
    ("🛤️ Manali", "Leh", "Manali"),
]

for i, (label, o, d) in enumerate(popular):
    with route_cols[i]:
        if st.button(label, use_container_width=True):
            origin = o
            destination = d
            search_btn = True


# ── Results ────────────────────────────────────────────────────────

if search_btn and destination:
    results = search_routes(origin, destination)
    if not results:
        results = search_destination(destination)
    
    if results:
        st.markdown("---")
        st.markdown(f"### 🗺️ Routes: {origin} → {destination}")
        
        for route in results:
            with st.expander(f"**{route['origin']} → {route['destination']}**", expanded=True):
                
                if route.get("via"):
                    st.caption(f"Via: {route['via']}")
                
                # Shared taxi
                taxi = route.get("shared_taxi")
                if taxi:
                    st.markdown("#### 🚕 Shared Taxi")
                    
                    t1, t2, t3 = st.columns(3)
                    with t1:
                        st.metric("Cost", f"₹{taxi['cost_min']}-{taxi['cost_max']}")
                    with t2:
                        st.metric("Duration", taxi['duration'])
                    with t3:
                        st.metric("Seats", f"{taxi['seats']} (leaves when full)")
                    
                    st.write(f"**Departures:** {', '.join(taxi['departures'])}")
                    st.write(f"**Stand:** {taxi['stand']}")
                    if taxi.get("notes"):
                        st.info(taxi['notes'])
                
                # Bus
                bus = route.get("bus")
                if bus:
                    st.markdown("#### 🚌 Bus")
                    
                    b1, b2, b3 = st.columns(3)
                    with b1:
                        st.metric("Cost", f"₹{bus['cost']}")
                    with b2:
                        st.metric("Duration", bus['duration'])
                    with b3:
                        st.metric("Operator", bus['operator'])
                    
                    st.write(f"**Departures:** {', '.join(bus['departures'])}")
                    st.write(f"**Stand:** {bus['stand']}")
                    st.write(f"**Frequency:** {bus.get('frequency', 'Check locally')}")
                
                # Season & Stops
                if route.get("season"):
                    st.write(f"📅 **Season:** {route['season']}")
                
                served = route.get("destinations_served", [])
                if served:
                    st.write(f"📍 **Stops:** {', '.join(served)}")
                
                # Tips
                tips = route.get("tips", [])
                if tips:
                    st.markdown("#### 💡 Tips")
                    for tip in tips:
                        st.write(f"• {tip}")
    else:
        st.warning(f"No routes found for **{origin} → {destination}**")
        st.info("Try: Leh → Nubra, Leh → Pangong, Leh → Kargil, Leh → Manali")


# ── All Routes ─────────────────────────────────────────────────────

st.markdown("---")
st.markdown("### 📋 All Routes")

routes = list_all_routes()
route_options = {f"{r['origin']} → {r['destination']}": r for r in routes}

selected = st.selectbox("Select a route for details:", list(route_options.keys()))

if selected:
    route = route_options[selected]
    
    with st.expander("Full Details", expanded=True):
        taxi = route.get("shared_taxi")
        bus = route.get("bus")
        
        if taxi:
            st.markdown("#### 🚕 Shared Taxi")
            st.write(f"**Departures:** {', '.join(taxi['departures'])}")
            st.write(f"**Cost:** ₹{taxi['cost_min']} - ₹{taxi['cost_max']}")
            st.write(f"**Duration:** {taxi['duration']}")
            st.write(f"**Stand:** {taxi['stand']}")
        
        if bus:
            st.markdown("#### 🚌 Bus")
            st.write(f"**Operator:** {bus['operator']}")
            st.write(f"**Departures:** {', '.join(bus['departures'])}")
            st.write(f"**Cost:** ₹{bus['cost']}")
            st.write(f"**Duration:** {bus['duration']}")
        
        tips = route.get("tips", [])
        if tips:
            st.markdown("#### 💡 Tips")
            for tip in tips:
                st.write(f"• {tip}")


# ── Stands ─────────────────────────────────────────────────────────

st.markdown("---")
st.markdown("### 📍 Taxi & Bus Stands")

stands = list_stands()
for stand in stands:
    with st.expander(f"📍 {stand['name']}"):
        st.write(f"**Location:** {stand['location']}")
        st.write(f"**Type:** {stand['type'].replace('_', ' ').title()}")
        st.write(f"**Timing:** {stand.get('timing', 'Check locally')}")
        
        services = stand.get("services", [])
        if services:
            st.write(f"**Services:** {', '.join(services)}")
        
        routes_from = stand.get("routes_from_here", [])
        if routes_from:
            st.write(f"**Routes from here:** {', '.join(routes_from)}")
        
        if stand.get("tips"):
            st.info(stand['tips'])


# ── Footer ─────────────────────────────────────────────────────────

st.markdown("---")
st.caption(
    "Built by [Nawang Dorjay](https://github.com/nawangdorjay) — "
    "from Nubra Valley, Leh, Ladakh. "
    "Data may not reflect latest changes — confirm locally."
)
