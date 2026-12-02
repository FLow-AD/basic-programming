import streamlit as st

st.title("Promo Kedai Minuman")

# Input
n_drinks = st.number_input("Jumlah cup yang dibeli", min_value=0, step=1)

# Proses dan output
if n_drinks >= 6:
    st.success("Selamat! Kamu mendapatkan FREE minuman!")
elif n_drinks >= 3:
    st.success("Selamat! Kamu mendapatkan FREE es krim!")
else:
    st.info(f"Kamu perlu {3 - n_drinks} lagi untuk mendapatkan FREE es krim!")
