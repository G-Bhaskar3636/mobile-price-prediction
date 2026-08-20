import streamlit as st
import requests

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Mobile Price Predictor",
    page_icon="📱",
    layout="centered"
)

API_URL = "http://127.0.0.1:8000/predict"


# -----------------------------
# Title
# -----------------------------

st.title("📱 Mobile Price Predictor")

st.write(
    "Enter the mobile specifications below to estimate its price."
)

st.divider()


# -----------------------------
# Input Section
# -----------------------------

st.subheader("📋 Mobile Specifications")


col1, col2 = st.columns(2)


with col1:

    brand = st.selectbox(
        "Brand",
        [
            "Realme",
            "Samsung",
            "Vivo",
            "Oppo",
            "Xiaomi",
            "Motorola",
            "Others",
            "Oneplus",
            "Poco",
            "Apple",
            "Iqoo",
            "Infinix",
            "Lava",
            "Tecno",
            "Google",
            "Nothing"
        ]
    )

    ram_gb = st.selectbox(
        "RAM (GB)",
        [2, 3, 4, 6, 8, 12, 16, 24]
    )

    storage_gb = st.selectbox(
        "Storage (GB)",
        [32, 64, 128, 256, 512, 1024, 2048]
    )

    battery_mah = st.slider(
        "Battery (mAh)",
        min_value=1000,
        max_value=10000,
        value=5000,
        step=100
    )


with col2:

    screen_inch = st.slider(
        "Screen Size (inch)",
        min_value=3.0,
        max_value=10.0,
        value=6.7,
        step=0.01
    )

    os_name = st.selectbox(
        "Operating System",
        ["Android", "iOS"]
    )

    processor = st.selectbox(
        "Processor",
        [
            "Dimensity",
            "Snapdragon",
            "Other",
            "Exynos",
            "Helio",
            "Bionic",
            "Tensor"
        ]
    )

    ppi = st.slider(
        "PPI",
        min_value=100,
        max_value=1000,
        value=395,
        step=1
    )


st.divider()


# -----------------------------
# Prediction
# -----------------------------

predict_button = st.button(
    "🔮 Predict Price",
    use_container_width=True
)


if predict_button:

    input_data = {
        "brand": brand,
        "ram_gb": ram_gb,
        "storage_gb": storage_gb,
        "battery_mah": battery_mah,
        "screen_inch": screen_inch,
        "os_name": os_name,
        "processor": processor,
        "ppi": ppi
    }

    try:

        with st.spinner("Predicting mobile price..."):

            response = requests.post(
                API_URL,
                json=input_data,
                timeout=10
            )

        if response.status_code == 200:

            result = response.json()

            predicted_price = result["predicted_price"]

            st.success("Prediction completed!")

            st.subheader("💰 Estimated Price")

            st.metric(
                label="Predicted Mobile Price",
                value=f"₹{predicted_price:,.2f}"
            )

        else:

            st.error(
                f"API returned an error: {response.status_code}"
            )

    except requests.exceptions.ConnectionError:

        st.error(
            "❌ Could not connect to the FastAPI backend."
        )

        st.info(
            "Make sure FastAPI is running on port 8000."
        )

    except requests.exceptions.Timeout:

        st.error(
            "⏱️ The request took too long. Please try again."
        )

    except Exception as e:

        st.error(
            f"Something went wrong: {e}"
        )