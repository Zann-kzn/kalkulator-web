import streamlit as st
import math
from calculator_engine import CalculatorEngine

# Konfigurasi Halaman Web
st.set_page_config(page_title="Kalkulator Scientific", page_icon="🧮", layout="centered")

st.title("🧮 Kalkulator Scientific Web")
st.write("Aplikasi kalkulator berbasis web menggunakan Python & Streamlit.")

# Pilih Mode
mode = st.sidebar.selectbox("Pilih Fitur Kalkulator", ["Operasi Dasar", "FPB & KPK"])

if mode == "Operasi Dasar":
    st.subheader("➕➖✖️➗ Operasi Aritmatika Dasar")
    
    col1, col2 = st.columns(2)
    with col1:
        a = st.number_input("Masukkan Angka Pertama (a)", value=0.0)
    with col2:
        b = st.number_input("Masukkan Angka Kedua (b)", value=0.0)
        
    operasi = st.selectbox("Pilih Operasi", ["Tambah (+)", "Kurang (-)", "Kali (*)", "Bagi (/)"])
    
    if st.button("Hitung", type="primary"):
        try:
            if operasi == "Tambah (+)":
                hasil = CalculatorEngine.tambah(a, b)
            elif operasi == "Kurang (-)":
                hasil = CalculatorEngine.kurang(a, b)
            elif operasi == "Kali (*)":
                hasil = CalculatorEngine.kali(a, b)
            elif operasi == "Bagi (/)":
                hasil = CalculatorEngine.bagi(a, b)
            st.success(f"**Hasil:** {hasil}")
        except Exception as e:
            st.error(f"Error: {e}")

elif mode == "FPB & KPK":
    st.subheader("🔢 Menghitung FPB & KPK")
    
    opsi = st.radio("Pilih Jenis Hitungan", ["FPB", "KPK"])
    input_angka = st.text_input("Masukkan angka-angka (pisahkan dengan koma)", value="12, 18, 24")
    
    if st.button("Hitung FPB/KPK", type="primary"):
        try:
            # Mengubah teks angka menjadi list integer
            daftar_angka = [int(x.strip()) for x in input_angka.split(",") if x.strip()]
            
            if opsi == "FPB":
                hasil = CalculatorEngine.fpb(*daftar_angka)
            else:
                hasil = CalculatorEngine.kpk(*daftar_angka)
                
            st.success(f"**Hasil {opsi}:** {hasil}")
        except Exception as e:
            st.error(f"Terjadi kesalahan input: {e}")