import streamlit as st
import pandas as pd
import pickle
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="Flood Risk Prediction App",
    page_icon="🌊",
    layout="wide"
)

# Exact 20 features extracted from the XGBoost model metadata
FEATURES = [
    "MonsoonIntensity",
    "TopographyDrainage",
    "RiverManagement",
    "Deforestation",
    "Urbanization",
    "ClimateChange",
    "DamsQuality",
    "Siltation",
    "AgriculturalPractices",
    "Encroachments",
    "IneffectiveDisasterPreparedness",
    "DrainageSystems",
    "CoastalVulnerability",
    "Landslides",
    "Watersheds",
    "DeterioratingInfrastructure",
    "PopulationScore",
    "WetlandLoss",
    "InadequatePlanning",
    "PoliticalFactors"
]

# Load the serialized XGBRegressor model
@st.cache_resource
def load_model(model_path="model.pkl"):
    if not os.path.exists(model_path):
        return None
    try:
        return joblib.load(model_path)
    except Exception:
        with open(model_path, "rb") as f:
            return pickle.load(f)

model = load_model()

# UI Header
st.title("🌊 Flood Probability & Risk Predictor")
st.markdown("Adjust the 20 environmental, infrastructure, and planning indicators below (typically scored on a scale of `0` to `20`) to estimate flood probability.")

if model is None:
    st.error("⚠️ Model file `model.pkl` not found! Please make sure your serialized model file is in the same directory as `app.py` and named `model.pkl`.")
    st.stop()

# Organize inputs into 4 clean columns
st.subheader("Input Parameters")
cols = st.columns(4)
input_data = {}

for idx, feature in enumerate(FEATURES):
    # Format camelCase feature names into readable labels (e.g., "Monsoon Intensity")
    readable_label = "".join([" " + c if c.isupper() else c for c in feature]).strip()
    
    with cols[idx % 4]:
        input_data[feature] = st.number_input(
            label=readable_label,
            min_value=0,
            max_value=20,
            value=5,
            step=1,
            key=feature
        )

st.divider()

# Prediction Action
if st.button("Predict Flood Probability", type="primary", use_container_width=True):
    # Create DataFrame with exact column order expected by XGBoost
    input_df = pd.DataFrame([input_data])[FEATURES]
    
    prediction = model.predict(input_df)[0]
    
    # Clamp probability display between 0 and 1 if needed, while showing raw score
    prob_percent = max(0.0, min(100.0, float(prediction) * 100))
    
    col_res1, col_res2 = st.columns(2)
    with col_res1:
        st.metric(label="Predicted Flood Probability", value=f"{prob_percent:.2f}%")
    with col_res2:
        if prediction >= 0.65:
            st.error("🚨 **High Flood Risk** — Immediate mitigation and preparedness advised.")
        elif prediction >= 0.45:
            st.warning("⚠️ **Moderate Flood Risk** — Monitor drainage and weather conditions.")
        else:
            st.success("✅ **Low Flood Risk** — Conditions appear relatively stable.")import streamlit as st
import pandas as pd
import pickle
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="Flood Risk Prediction App",
    page_icon="🌊",
    layout="wide"
)

# Exact 20 features extracted from the XGBoost model metadata
FEATURES = [
    "MonsoonIntensity",
    "TopographyDrainage",
    "RiverManagement",
    "Deforestation",
    "Urbanization",
    "ClimateChange",
    "DamsQuality",
    "Siltation",
    "AgriculturalPractices",
    "Encroachments",
    "IneffectiveDisasterPreparedness",
    "DrainageSystems",
    "CoastalVulnerability",
    "Landslides",
    "Watersheds",
    "DeterioratingInfrastructure",
    "PopulationScore",
    "WetlandLoss",
    "InadequatePlanning",
    "PoliticalFactors"
]

# Load the serialized XGBRegressor model
@st.cache_resource
def load_model(model_path="model.pkl"):
    if not os.path.exists(model_path):
        return None
    try:
        return joblib.load(model_path)
    except Exception:
        with open(model_path, "rb") as f:
            return pickle.load(f)

model = load_model()

# UI Header
st.title("🌊 Flood Probability & Risk Predictor")
st.markdown("Adjust the 20 environmental, infrastructure, and planning indicators below (typically scored on a scale of `0` to `20`) to estimate flood probability.")

if model is None:
    st.error("⚠️ Model file `model.pkl` not found! Please make sure your serialized model file is in the same directory as `app.py` and named `model.pkl`.")
    st.stop()

# Organize inputs into 4 clean columns
st.subheader("Input Parameters")
cols = st.columns(4)
input_data = {}

for idx, feature in enumerate(FEATURES):
    # Format camelCase feature names into readable labels (e.g., "Monsoon Intensity")
    readable_label = "".join([" " + c if c.isupper() else c for c in feature]).strip()
    
    with cols[idx % 4]:
        input_data[feature] = st.number_input(
            label=readable_label,
            min_value=0,
            max_value=20,
            value=5,
            step=1,
            key=feature
        )

st.divider()

# Prediction Action
if st.button("Predict Flood Probability", type="primary", use_container_width=True):
    # Create DataFrame with exact column order expected by XGBoost
    input_df = pd.DataFrame([input_data])[FEATURES]
    
    prediction = model.predict(input_df)[0]
    
    # Clamp probability display between 0 and 1 if needed, while showing raw score
    prob_percent = max(0.0, min(100.0, float(prediction) * 100))
    
    col_res1, col_res2 = st.columns(2)
    with col_res1:
        st.metric(label="Predicted Flood Probability", value=f"{prob_percent:.2f}%")
    with col_res2:
        if prediction >= 0.65:
            st.error("🚨 **High Flood Risk** — Immediate mitigation and preparedness advised.")
        elif prediction >= 0.45:
            st.warning("⚠️ **Moderate Flood Risk** — Monitor drainage and weather conditions.")
        else:
            st.success("✅ **Low Flood Risk** — Conditions appear relatively stable.")
