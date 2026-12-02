# app_eoq.py
# Version: 1.1
# Date: 2026-12-02
# Changes: v1.1 nama file app_draf.py diganti app_eoq.py. v1.0 draf aplikasi EOQ buatan "mahasiswa magang" untuk bahan diskusi kelas (sengaja bermasalah).
import streamlit as st
import math

st.title("Aplikasi EOQ")

d = st.text_input("Permintaan")
s = st.text_input("Biaya")
h = st.text_input("Biaya simpan")

if st.button("Hitung"):
    d = float(d)
    s = float(s)
    h = float(h)
    eoq = math.sqrt(2 * d * s) / h
    total = d / eoq * s + eoq / 2 * h
    st.write(eoq)
    st.write(total)
