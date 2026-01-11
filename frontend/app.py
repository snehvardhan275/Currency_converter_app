import streamlit as st
import requests
import os

st.set_page_config(page_title="Currency Converter", page_icon="💱", layout="wide")

BACKEND_URL = os.environ.get('BACKEND_URL', 'http://localhost:5000')

st.title("💱 Currency Converter")
st.markdown("Convert currencies with PPP analysis and trend insights")

@st.cache_data(ttl=300)
def get_currencies():
    try:
        response = requests.get(f"{BACKEND_URL}/currencies", timeout=5)
        return response.json()
    except:
        return ["USD", "INR", "EUR", "GBP", "JPY", "CAD", "AUD"]

currencies = get_currencies()

col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
with col1:
    amount = st.number_input("Amount", min_value=0.01, value=100.0)
with col2:
    from_currency = st.selectbox("From", currencies, index=0)
with col3:
    to_currency = st.selectbox("To", currencies, index=1 if len(currencies) > 1 else 0)
with col4:
    st.write("")
    st.write("")
    convert_btn = st.button("🔄 Convert", type="primary")

if convert_btn:
    try:
        response = requests.get(f"{BACKEND_URL}/convert", params={"from": from_currency, "to": to_currency, "amount": amount}, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            st.success(f"💰 **{amount} {from_currency} = {result['result']} {to_currency}**")
            
            tab1, tab2 = st.tabs(["🛒 Purchasing Power", "📈 Trend Analysis"])
            
            with tab1:
                try:
                    currency_to_country = {"INR": "India", "USD": "USA", "EUR": "Germany", "GBP": "UK", "JPY": "Japan", "AUD": "Australia", "CAD": "Canada"}
                    country = currency_to_country.get(to_currency, "USA")
                    
                    ppp_response = requests.get(f"{BACKEND_URL}/ppp", params={"amount": result['result'], "country": country}, timeout=5)
                    if ppp_response.status_code == 200:
                        ppp_data = ppp_response.json()
                        st.write(f"**{result['result']} {to_currency} can buy in {country}:**")
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("🎬 Movies", f"{ppp_data['purchasing_power']['movie_tickets']}")
                            st.metric("🚌 Bus Days", f"{ppp_data['purchasing_power']['bus_travel_days']}")
                        with col2:
                            st.metric("🍽️ Meals", f"{ppp_data['purchasing_power']['restaurant_meals']}")
                            st.metric("🚕 Taxi KM", f"{ppp_data['purchasing_power']['taxi_km']}")
                        with col3:
                            st.metric("☕ Coffee", f"{ppp_data['purchasing_power']['coffee_cups']}")
                except:
                    st.warning("PPP analysis unavailable")
            
            with tab2:
                try:
                    trend_response = requests.get(f"{BACKEND_URL}/trend", params={"from": from_currency, "to": to_currency}, timeout=5)
                    if trend_response.status_code == 200:
                        trend_data = trend_response.json()
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Trend", f"{trend_data['trend']} {trend_data['signal']}")
                        with col2:
                            st.metric("Change", f"{trend_data['change_percent']}%")
                except:
                    st.warning("Trend analysis unavailable")
        else:
            st.error("❌ Conversion failed!")
    except:
        st.error("❌ Backend unavailable!")

with st.sidebar:
    st.header("📊 Status")
    try:
        health = requests.get(f"{BACKEND_URL}/health", timeout=3)
        if health.status_code == 200:
            st.success("✅ Backend Online")
        else:
            st.error("❌ Backend Offline")
    except:
        st.error("❌ Backend Offline")
    
    st.markdown("---")
    st.write("✅ Currency Conversion")
    st.write("✅ PPP Analysis") 
    st.write("✅ Trend Analysis")
