import streamlit as st 
import pandas as pd
import joblib

st.set_page_config(
    page_title = "klasifikasi pemilu",
    page_icon = ":camera:"
)

model = joblib.load("fadhil3.joblib")

st.title(":camera: ,Belajar klasifikasi pemilu 2024")
st.markdown("aplikasi untuk mengecek belajar klasifikasi hasil pemilu")

Provinsi = st.selectbox("Provinsi", ["DKI Jakarta","Jawa Barat","DIY","Jawa Tengah","Jawa Timur"])	
Kabupaten = st.selectbox("Kabupaten", ["Malang","Klaten","Boyolali","Bandung","Sragen","Bantul","Bekasi","Sleman","Solo","Kediri"])
Wilayah = st.selectbox("wialayah",["Kota","Desa"])	
Jumlah_DPT = st.slider("Jumlah dpt", 250, 700, 250)	
Pemilih_Hadir = st.slider("Pemilih hadir", 100, 700, 100)	
Usia_Rata2 = st.slider("usia", 30.0, 50.0, 30.0)	
Suara_Calon1 = st.slider("suara jokowi", 60, 435, 60)
Suara_Calon2 = st.slider("suara prabrowi", 50, 465, 50)

if st.button("Prediksi", type="primary"):
    data_baru = pd.DataFrame([[Provinsi,Kabupaten,Jumlah_DPT,Pemilih_Hadir,Usia_Rata2,Wilayah,Suara_Calon1,Suara_Calon2]], columns=["Provinsi","Kabupaten","Jumlah_DPT","Pemilih_Hadir","Usia_Rata2","Wilayah","Suara_Calon1","Suara_Calon2"])
    prediksi = model.predict(data_baru)[0]
    presentase = max(model.predict_proba(data_baru)[0])
    st.success(f"model memprediksi **{prediksi}** dengan tingkat keyakinan sebesar **{presentase*100:.2f}***")
    st.toast("Data berhasil diproses")
    st.snow()

st.divider()
st.caption("Akan ada **19 Juta Lapangan Pekerjaan**")