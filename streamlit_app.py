import streamlit as st

# ===============================
#        STYLE / CSS
# ===============================
st.set_page_config(page_title="Kalkulator Streamlit", page_icon="🧮")

st.markdown("""
    <style>
        .result-box {
            padding: 15px;
            background: #f0f0ff;
            border-radius: 12px;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
            margin-top: 10px;
            border: 2px solid #d0d0ff;
        }
        .title {
            text-align:center;
            font-size:35px;
            font-weight:700;
            color:#4c4cff;
        }
    </style>
""", unsafe_allow_html=True)

# ===============================
#         APLIKASI UTAMA
# ===============================

st.markdown("<div class='title'>🧮 Kalkulator Streamlit</div>", unsafe_allow_html=True)
st.write("Masukkan angka dan pilih operasi untuk menghitung.")

# Input angka
angka1 = st.number_input("Angka Pertama", value=0.0, step=1.0)
angka2 = st.number_input("Angka Kedua", value=0.0, step=1.0)

# Pilihan operasi
operasi = st.radio(
    "Pilih Operasi",
    ["Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)"]
)

# Tombol hitung
hitung = st.button("Hitung", type="primary")

# ===============================
#        LOGIKA PERHITUNGAN
# ===============================

if hitung:
    if operasi == "Tambah (+)":
        hasil = angka1 + angka2

    elif operasi == "Kurang (-)":
        hasil = angka1 - angka2

    elif operasi == "Kali (×)":
        hasil = angka1 * angka2

    elif operasi == "Bagi (÷)":
        if angka2 == 0:
            hasil = "Error: Tidak bisa membagi dengan 0"
        else:
            hasil = angka1 / angka2

    # Tampilkan hasil
    st.markdown(f"<div class='result-box'>Hasil: {hasil}</div>", unsafe_allow_html=True)
