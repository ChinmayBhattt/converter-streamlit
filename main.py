import streamlit as st
import requests

st.title("Live Currency Converter")
ammount = st.number_input("Enter The Ammount in INR", min_value=1)

target_currency = st.selectbox("Convert to:", ["USD", "EUR","GBP","JPY"])

if st.button("Convert"):
    url = "https://api.exchangerate-api.com/v4/latest/INR"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        rate = data["rates"][target_currency]
        converted = rate * ammount
        st.success(f"{ammount} INR = {converted: .2f} {target_currency}")
    else:
        st.error("Failed to fetch conversion rate")