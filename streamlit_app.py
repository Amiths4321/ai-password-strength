import streamlit as st
import requests

st.title("🔐 AI Password Strength Checker")

password = st.text_input("Enter Password", type="password")

if st.button("Check"):

    res = requests.post(
        "http://localhost:8000/check-password",
        json={"password": password}
    )

    data = res.json()

    st.write("Strength:", data["strength"])

    if data["issues"]:
        st.write("Issues:")
        for issue in data["issues"]:
            st.write("-", issue)