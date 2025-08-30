import streamlit as st
import requests
import random
from datetime import datetime

# Function to fetch ISS current location
def fetch_iss_location():
    response = requests.get("http://api.open-notify.org/iss-now.json")
    data = response.json()
    position = data["iss_position"]
    return float(position["latitude"]), float(position["longitude"])

# Function to fetch astronauts currently in space
def fetch_astronauts():
    response = requests.get("http://api.open-notify.org/astros.json")
    data = response.json()
    return data["people"]

# Random space facts
space_facts = [
    "Venus is the hottest planet in our solar system.",
    "A day on Venus is longer than its year.",
    "There are more stars in the universe than grains of sand on Earth.",
    "The moon is slowly drifting away from Earth.",
    "Neutron stars can spin at a rate of 600 rotations per second."
]

# Streamlit UI
st.set_page_config(page_title="StarTracker", layout="wide")
st.title("🚀 StarTracker - ISS Live Tracker & Space Dashboard")

# Display ISS location
latitude, longitude = fetch_iss_location()
st.subheader("🛰️ Current ISS Location")
st.map(data={"lat": [latitude], "lon": [longitude]})
st.markdown(f"**Latitude:** {latitude}  \n**Longitude:** {longitude}")

# Display astronauts
st.subheader("👩‍🚀 People Currently in Space")
astronauts = fetch_astronauts()
for astro in astronauts:
    st.markdown(f"- {astro['name']} aboard {astro['craft']}")

# Random space fact
st.subheader("🌌 Did You Know?")
st.info(random.choice(space_facts))

# Timestamp
st.caption(f"Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC")
