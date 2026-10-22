import json
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


ROOT = Path(__file__).parent
MODEL_PATH = ROOT / "models" / "model.joblib"
METRICS_PATH = ROOT / "models" / "metrics.json"


st.set_page_config(
    page_title="California House Value Estimator", 
    page_icon="🏡"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_metrics():
    return json.loads(METRICS_PATH.read_text())

if not MODEL_PATH.exists():
    st.error("models/model.joblib not found. Run train.py first!")
    st.stop()


model = load_model()
metrics = load_metrics()
final = metrics["results"]["Random Forest"]

st.title("California House Value Estimator")
st.write("Enter the features of a house to get the model's estimate.")


with st.sidebar:
    st.header("About the model")
    st.write(metrics["model"])
    st.metric("Test RMSE", final["test_rmse"])
    st.metric("Test R2", final["test_r2"])
    st.caption("Trained on the California housing dataset")

# MedInc,HouseAge,AveRooms,AveBedrms,Population,AveOccup,Latitude,Longitude
col1, col2 = st.columns(2)
with col1:
    med_inc = st.slider("MedInc", 0.0, 15.0, 3.5)
    house_age = st.slider("HouseAge", 1.0, 52.0, 28.0)
    ave_rooms = st.slider("AveRooms", 1.0, 10.0, 5.0)
    ave_bedrooms = st.slider("AveBedrms", 0.5, 3.0, 1.0)
with col2:
    ave_occp = st.slider("AveOccup", 1.0, 6.0, 3.0)
    population = st.number_input("Population", 3, 35000, 1200)
    lat = st.number_input("Latitude", 32.5, 42.0, 34.2)
    lon = st.number_input("Longitude", -124.4, -114.3, -118.3)

if st.button("Predict", type="primary"):
    new_house = pd.DataFrame([{
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrooms,
        "Population": population,
        "AveOccup": ave_occp,
        "Latitude": lat,
        "Longitude": lon
    }])[model.feature_names_in_]

    prediction = model.predict(new_house)[0]

    st.metric("Estimated value:", f"${prediction * 100_000:,.0f}")

    if prediction >= 4.5:
        st.info("It can be underestimated!")

    st.map(pd.DataFrame({"lat": [lat], "lon": [lon]}))