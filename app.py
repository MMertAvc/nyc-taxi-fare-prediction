
import streamlit as st
import joblib
import numpy as np
from math import radians, sin, cos, sqrt, asin
from datetime import datetime

def haversine(lon1, lat1, lon2, lat2):
    R = 6371
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    dlon, dlat = lon2 - lon1, lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    return R * 2 * asin(sqrt(a))

model = joblib.load('model.pkl')

st.title("NYC Taxi Fare Prediction")

pickup = st.date_input("Pickup Date")
time = st.time_input("Pickup Time")
pickup_lat = st.number_input("Pickup Latitude", value=40.76)
pickup_lon = st.number_input("Pickup Longitude", value=-73.97)
dropoff_lat = st.number_input("Dropoff Latitude", value=40.77)
dropoff_lon = st.number_input("Dropoff Longitude", value=-73.98)
passenger_count = st.slider("Passenger Count", 1, 6, 1)

if st.button("Predict Fare"):
    dt = datetime.combine(pickup, time)
    year, month, day, hour, weekday = dt.year, dt.month, dt.day, dt.hour, dt.weekday()
    distance = haversine(pickup_lon, pickup_lat, dropoff_lon, dropoff_lat)
    features = np.array([[pickup_lon, pickup_lat, dropoff_lon, dropoff_lat, passenger_count,
                          year, month, day, hour, weekday, distance]])
    fare = model.predict(features)[0]
    st.success(f"Predicted Fare: ${fare:.2f}")
