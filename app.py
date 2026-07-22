"""
Fiber Optic Latency Simulator
Compares solid-core (glass) vs hollow-core (air) fiber latency
between two cities.
"""

import streamlit as st
from haversine import distance_between_cities, CITIES
from latency_calc import compare_mediums

st.set_page_config(page_title="Fiber Latency Simulator", page_icon="📡", layout="centered")

st.title("📡 Fiber Optic Latency Simulator")
st.caption("Solid-core glass vs hollow-core air fiber — how much does removing the glass actually save?")

# --- City selection ---
city_labels = {key: key.replace("_", " ").title() for key in CITIES}

col1, col2 = st.columns(2)
with col1:
    city1_key = st.selectbox("From", options=list(CITIES.keys()), format_func=lambda k: city_labels[k], index=0)
with col2:
    city2_key = st.selectbox("To", options=list(CITIES.keys()), format_func=lambda k: city_labels[k], index=1)

if city1_key == city2_key:
    st.warning("Pick two different cities to see a real comparison.")
    st.stop()

distance_km = distance_between_cities(city1_key, city2_key)
result = compare_mediums(distance_km)

st.metric("Straight-line distance", f"{distance_km:,.0f} km")

st.divider()

# --- Results side by side ---
solid = result["solid_core"]
hollow = result["hollow_core"]

col1, col2 = st.columns(2)
with col1:
    st.subheader("🔵 Solid-core (glass)")
    st.metric("Theoretical latency", f"{solid['theoretical_ms']} ms")
    st.metric("Realistic latency", f"{solid['realistic_ms']} ms")

with col2:
    st.subheader("🟢 Hollow-core (air)")
    st.metric("Theoretical latency", f"{hollow['theoretical_ms']} ms")
    st.metric("Realistic latency", f"{hollow['realistic_ms']} ms")

st.divider()

# --- Improvement callout ---
st.success(f"⚡ Hollow-core is **{result['improvement_pct']}% faster** on realistic latency for this route.")

# --- Simple visual race bar ---
st.subheader("Latency race (realistic)")
max_ms = max(solid["realistic_ms"], hollow["realistic_ms"])

st.write(f"Solid-core — {solid['realistic_ms']} ms")
st.progress(solid["realistic_ms"] / max_ms)

st.write(f"Hollow-core — {hollow['realistic_ms']} ms")
st.progress(hollow["realistic_ms"] / max_ms)

with st.expander("How this is calculated"):
    st.markdown(f"""
    - Distance is calculated using the **haversine formula** (great-circle distance between two lat/long points).
    - **Theoretical latency** = distance ÷ speed of light in that medium (straight line, no real-world overhead).
    - **Realistic latency** adds route curvature overhead (~15%, since cables don't travel in straight lines) and amplifier delay (signal boosters needed roughly every 80km).
    - Refractive index used: glass = 1.46, air = 1.0003 (light travels slower through denser materials).
    """)
