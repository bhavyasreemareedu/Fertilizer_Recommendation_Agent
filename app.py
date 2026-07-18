import streamlit as st
import pandas as pd

# Page Setup
st.set_page_config(
    page_title="🌾 Crop Fertilizer Agent",
    page_icon="🌾",
    layout="wide"
)

# Title
st.title("🌾 Smart Crop Fertilizer Agent")
st.markdown("### AI-Based Fertilizer Recommendation and Farming Guidance")
st.divider()

# Crop Data
crop_data = {
    "Rice": {
        "fertilizer": "Urea",
        "water": "High",
        "tip": "Maintain standing water during growth."
    },
    "Wheat": {
        "fertilizer": "DAP",
        "water": "Medium",
        "tip": "Irrigate during flowering stage."
    },
    "Cotton": {
        "fertilizer": "Ammonium Sulphate",
        "water": "Medium",
        "tip": "Monitor pests regularly."
    },
    "Maize": {
        "fertilizer": "NPK",
        "water": "Medium",
        "tip": "Apply nitrogen in split doses."
    },
    "Sugarcane": {
        "fertilizer": "NPK",
        "water": "High",
        "tip": "Use organic manure for better yield."
    },
    "Tomato": {
        "fertilizer": "Potash",
        "water": "Medium",
        "tip": "Avoid water stagnation."
    },
    "Potato": {
        "fertilizer": "DAP",
        "water": "Medium",
        "tip": "Maintain proper soil moisture."
    },
    "Banana": {
        "fertilizer": "Urea",
        "water": "High",
        "tip": "Regular irrigation improves yield."
    }
}

# Crop Selection
st.header("🌱 Crop Selection")

crop = st.selectbox(
    "Select Crop",
    list(crop_data.keys())
)

# Fertilizer Recommendation
st.header("🧪 Fertilizer Recommendation")

fertilizer = crop_data[crop]["fertilizer"]

st.success(f"Recommended Fertilizer: {fertilizer}")

# Temperature Input
st.header("🌡 Temperature Analysis")

temperature = st.slider(
    "Current Temperature (°C)",
    0,
    50,
    30
)

if temperature < 15:
    st.warning("Temperature is low. Crop growth may slow down.")
elif temperature <= 35:
    st.success("Temperature is suitable for crop growth.")
else:
    st.error("High temperature detected. Increase irrigation frequency.")

# Weather Suggestion
st.header("🌦 Weather Advisory")

if temperature > 35:
    st.warning("Hot Weather: Apply irrigation during morning/evening.")
elif temperature < 15:
    st.info("Cold Weather: Protect crops from frost.")
else:
    st.success("Weather conditions are favorable.")

# Water Requirement
st.header("💧 Water Requirement")

st.info(
    f"Water Requirement for {crop}: {crop_data[crop]['water']}"
)

# Farming Tips
st.header("💡 Farming Tips")

st.success(
    crop_data[crop]["tip"]
)

# Fertilizer Schedule
st.header("📅 Fertilizer Application Schedule")

st.table({
    "Stage": [
        "Basal Dose",
        "Vegetative Stage",
        "Flowering Stage"
    ],
    "Days After Planting": [
        0,
        30,
        60
    ]
})
# Footer
st.divider()
st.caption("🌾 Smart Agricultural Agent for Crop and Fertilizer Guidance")
st.header("📜 Recommendation History")

try:
    history = pd.read_csv("history.csv")

    st.dataframe(
        history.tail(20),
        use_container_width=True
    )

except:
    st.info("No history available.")
if st.button("🗑 Clear History"):
    pd.DataFrame(
        columns=["Date_Time", "Crop", "Fertilizer"]
    ).to_csv("history.csv", index=False)

    st.success("History Cleared Successfully!")
    st.header("👨‍🌾 Farmer Details")

farmer_name = st.text_input("Farmer Name")
village = st.text_input("Village")
state = st.selectbox(
    "State",
    ["Andhra Pradesh", "Telangana", "Karnataka", "Tamil Nadu", "Kerala"]
)
st.header("🧪 Soil Health Status")

nitrogen = st.slider(
    "Soil Nitrogen Level (kg/ha)",
    0,
    120,
    60
)

if nitrogen < 40:
    st.error("Nitrogen Deficient")
elif nitrogen < 80:
    st.warning("Nitrogen Moderate")
else:
    st.success("Nitrogen Sufficient")
st.header("📈 Expected Yield")

if crop == "Rice":
    yield_est = 5.5
elif crop == "Wheat":
    yield_est = 4.2
else:
    yield_est = 3.8

st.metric("Expected Yield (tons/hectare)", yield_est)
st.header("💰 Fertilizer Cost Estimation")

costs = {
    "Urea": 300,
    "DAP": 1350,
    "NPK": 1200,
    "Potash": 900,
    "SSP": 450,
    "Ammonium Sulphate": 700
}

st.metric(
    "Estimated Fertilizer Cost (₹/bag)",
    costs.get(fertilizer, 0)
)
st.header("🐛 Pest & Disease Alerts")

alerts = {
    "Rice": "Watch for Brown Plant Hopper.",
    "Cotton": "Monitor Pink Bollworm.",
    "Tomato": "Check for Leaf Curl Virus.",
    "Potato": "Watch for Late Blight."
}

st.warning(alerts.get(crop, "No major alerts currently."))
st.header("🤖 Agriculture Assistant")

question = st.text_input("Ask a farming question")

if question:
    st.write("Suggestion:")
    st.success(
        "Maintain soil moisture and apply fertilizer according to soil nutrient levels."
    )
