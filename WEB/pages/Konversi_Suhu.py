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

celsius = st.number_input("Masukkan suhu dalam Celsius", value=0.0)

fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
reamur = celsius * 4 / 5

st.subheader(f"Hasil Konversi dari {celsius:,.0f} °C:")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label = "°C (Celsius)", value = f"°C {celsius:,.2f}")
with col2:
    st.metric(label = "°K (Kelvin)", value = f"°K {kelvin:,.2f}")
with col3:
    st.metric(label = "°R (Reamur)", value = f"°R {reamur:,.2f}")

if celsius >= 100:
    st.error("Air Mendidih! 🔥")
elif celsius <= 0:
    st.info("Air Membeku! 🧊")
else:
    st.success("Air dalam Bentuk Cair 💧")

st.page_link ("pages/Beranda.py", label="Kembali ke Beranda", icon="🏠")
