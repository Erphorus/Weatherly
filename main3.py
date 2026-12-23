import requests
import streamlit as st

st.set_page_config(page_title="Weatherly", page_icon="⛅", layout="wide")
kota = st.text_input("Enter Your City", placeholder="e.g. Jakarta")

st.title("Your Simple Weather Forecast")
st.write("Get Real-time weather updates for you.")
st.success("Here we go!")

if kota: 
    geo_base = "https://geocoding-api." + "open-meteo.com" + "/v1/search"
    geo_params = {
        "name": kota,
        "count": 1,
        "language": "en",
        "format": "json",
    }
    geo_res = requests.get(geo_base, params=geo_params).json()

    if "results" in geo_res:
        lokasi = geo_res["results"][0]
        lat = lokasi["latitude"]
        lon = lokasi["longitude"]

        weather_base = "https://api." + "open-meteo.com" + "/v1/forecast"
        weather_params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"

        }
        weather_res = requests.get(weather_base, params=weather_params).json()
        current = weather_res["current"]

        suhu = current["temperature_2m"]
        kelembapan = current["relative_humidity_2m"]
        angin = current["wind_speed_10m"]

        col1, col2, col3 = st.columns(3)
        col1.metric("🌡️ Temperature", f"{suhu} °C")
        col2.metric("💧 Humidity", f"{kelembapan}%")
        col3.metric("💨 Wind", f"{angin} km/h") 

    else:
        st.error("City not found")
else:
    st.info("Type the city name to find the weather") 