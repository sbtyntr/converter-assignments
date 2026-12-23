import streamlit as st

st.markdown(
    """
<div style="
background-color: #597058;
padding: 25px;
border-radius: 15px;
text-align: center;
border: 1px solid #d3d3d3;
">
<h1 style="color: #ffffff; margin-bottom: 5px;">💰 Aplikasi Konverter Mata Uang</h1>
    <p style="color: #ffffff; font-size: 16px;">
    Masukkan Satuan Mata Uang Anda (Dalam Rp).
    </p>
</div>
""",
unsafe_allow_html=True
)

rp = st.number_input("Masukkan Satuan Mata Uang Dalam Rupiah", value=0.0)

usd = rp / 18500
eur = rp / 19800
jpy = rp / 115
cny = rp / 2750
sgd = rp / 14200

st.subheader(f"Hasil Konversi dari Rp {rp:,.0f}:")

col1, col2 = st.columns(2)

with col1:
    st.metric(label = "USD (Dolar AS)", value = f"US$ {usd:,.2f}")
with col2:
    st.metric(label = "EUR (Euro)", value = f"€ {eur:,.2f}")

col3, col4, col5 = st.columns(3)

with col3:
    st.metric(label = "JPY (Yen Jepang)", value = f"JP¥ {jpy:,.2f}")
with col4:
    st.metric(label = "CNY (Yuan Tiongkok)", value = f"CN¥ {cny:,.2f}")
with col5:
    st.metric(label = "SGD (Dolar Singapura)", value = f"SG$ {sgd:,.2f}")

st.page_link ("pages/Beranda.py", label="Kembali ke Beranda", icon="🏠")
