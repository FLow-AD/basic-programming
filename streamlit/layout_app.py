import streamlit as st

st.title("Ringkasan Belanja")
harga = st.sidebar.number_input("Harga per barang (Rp)",
                                min_value=0, value=30000, step=1000)
jumlah = st.sidebar.number_input("Jumlah barang", min_value=1, value=4)

total = harga * jumlah
diskon = total * 10 // 100 if total >= 100000 else 0

kiri, kanan = st.columns(2)
kiri.metric("Total", f"Rp{total:,}".replace(",", "."))
kanan.metric("Diskon", f"Rp{diskon:,}".replace(",", "."))
st.success(f"Bayar: Rp{total - diskon:,}".replace(",", "."))
