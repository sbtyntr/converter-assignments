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
    <h1 style="color: #ffffff; margin-bottom: 5px;">🔄️ Aplikasi Konverter Satuan</h1>
    <p style="color: #ffffff; font-size: 16px;">
    Silakan Pilih Jenis Konversi yang Anda Inginkan di Bawah Ini atau di Sebelah Kiri.
    </p>
    <style>
    .stApp{
    background-color: #37472a;
    }
    </style>
</div>
""",
unsafe_allow_html=True
)

st.write("")

beranda = st.Page("pages/Beranda.py", title = "Beranda", icon = "🏠")
uang = st.Page("pages/Konversi_Mata_Uang.py", title = "Konverter Mata Uang", icon = "💰")
berat = st.Page("pages/Konversi_Berat.py", title = "Konverter Berat", icon = "⚖️")
suhu = st.Page("pages/Konversi_Suhu.py", title = "Konverter Suhu", icon = "🌡️")

halaman = st.navigation([beranda, uang, berat, suhu])
halaman.run()
