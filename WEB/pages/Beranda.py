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
    <h1 style="color: #ffffff; margin-bottom: 5px;">🏠 Selamat Datang di Aplikasi Konverter!</h1>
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

st.markdown(
    """
    <style>
    div[data-testid="stPageLink"] a {
        background-color: #597058;
        padding: 18px 15px;
        border-radius: 12px;
        border: 2px solid #FFEAA7;
        justify-content: center;
        transition: 0.2s;
    }

    div[data-testid="stPageLink"] a p {
        font-size: 18px !important;
        font-weight: bold !important;
        color: #FFFFFF !important;
    }

    div[data-testid="stPageLink"] a:hover {
        background-color: #2c5f2d;
        transform: scale(1.03);
    }

    div[data-testid="stPageLink"] a {
    background-color: #597058;
    padding: 18px 10px;
    border-radius: 12px;
    border: 2px solid #FFEAA7;
    width: 100%;
    height: 75px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
}

    </style>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.page_link("pages/Konversi_Mata_Uang.py", label = "Konverter Mata Uang", icon = "💰")
with col2:
    st.page_link("pages/Konversi_Berat.py", label = "Konverter Berat", icon = "⚖️")
with col3:
    st.page_link("pages/Konversi_Suhu.py", label = "Konverter Suhu", icon = "🌡️")
