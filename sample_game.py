import streamlit as st
import random
import folium
from streamlit_folium import st_folium
from opencage.geocoder import OpenCageGeocode
import os
from dotenv import load_dotenv

# --- Load API key securely ---
if "OPENCAGE_KEY" in st.secrets:  # For Streamlit Cloud
    OPENCAGE_KEY = st.secrets["OPENCAGE_KEY"]
else:  # For local development with .env
    load_dotenv()
    OPENCAGE_KEY = os.getenv("OPENCAGE_KEY")

geocoder = OpenCageGeocode(OPENCAGE_KEY)

st.set_page_config(page_title="10M Random Location Challenge", layout="centered")

st.title("💰 The $10M Contract")
st.write("You get **$10M USD**, but you’ll be randomly transported anywhere in the world (including water).")
st.write("Note: I'm using a free tier of https://opencagedata.com/ API. If it gives you an error, probably I just ran out of credits. Come back tomorrow!")

# ✅ Use session_state to persist values
if "lat" not in st.session_state:
    st.session_state.lat = None
    st.session_state.lon = None
    st.session_state.place_name = None

if st.button("Accept the Contract"):
    # Generate new random coordinates
    st.session_state.lat = random.uniform(-90, 90)
    st.session_state.lon = random.uniform(-180, 180)

    # Reverse geocode (get location name)
    result = geocoder.reverse_geocode(st.session_state.lat, st.session_state.lon)
    if result:
        st.session_state.place_name = result[0]['formatted']
    else:
        st.session_state.place_name = "🌊 Middle of the Ocean"

# ✅ Only show map & details if coordinates exist
if st.session_state.lat is not None:
    m = folium.Map(location=[st.session_state.lat, st.session_state.lon], zoom_start=4)
    folium.Marker(
        [st.session_state.lat, st.session_state.lon],
        popup=st.session_state.place_name
    ).add_to(m)

    st_folium(m, width=700, height=500)

    st.success(f"📍 Location: {st.session_state.place_name}")
    st.info(f"**Coordinates:** {st.session_state.lat:.4f}, {st.session_state.lon:.4f}")
