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
<h1 style="color: #ffffff; margin-bottom: 5px;">⚖️ Aplikasi Konverter Berat</h1>
    <p style="color: #ffffff; font-size: 16px;">
    Masukkan Satuan Berat Anda (Dalam gram).
    </p>
</div>
""",
unsafe_allow_html=True
)

g = st.number_input("Masukkan Satuan Mata Uang Dalam Gram", value=0.0)

kg = g / 1000
ons = g / 100
mg = g * 1000

st.subheader(f"Hasil Konversi dari {g:,.0f} g:")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label = "kg (Kilogram)", value = f"kg {kg:,.2f}")
with col2:
    st.metric(label = "hg = ons (Hektogram = Ons)", value = f"ons {ons:,.2f}")
with col3:
    st.metric(label = "mg (Miligram)", value = f"mg {mg:,.2f}")

st.page_link ("pages/Beranda.py", label="Kembali ke Beranda", icon="🏠")
