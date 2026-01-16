import streamlit as st
import numpy as np
from models.hebb import HebbModel
from models.perceptron import PerceptronModel
from models.neuron import SimpleNN
from utils.recommendation import get_recommendation  

# 🌸 Konfigurasi tampilan Streamlit
st.set_page_config(
    page_title="Skin Type Detector 🌿",
    page_icon="💆‍♀️",
    layout="centered"
)

# 🌈 CSS aesthetic
st.markdown("""
    <style>
        body { background-color: #fffafc; }
        .main-title { font-family: 'Poppins', sans-serif; color: #ff66b3; text-align: center; font-size: 36px; font-weight: 700; }
        .sub-title { text-align: center; font-size: 18px; color: #666; }
        .result-card { background-color: #ffe6f0; border-radius: 20px; padding: 20px; box-shadow: 0px 0px 10px #ffd6e7; margin-top: 20px; }
    </style>
""", unsafe_allow_html=True)

# 🌸 Judul & subtitle
st.markdown("<h1 class='main-title'>💆‍♀️ Skin Type Prediction App</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Temukan jenis kulitmu & rekomendasi perawatan yang cocok 💖</p>", unsafe_allow_html=True)

st.divider()

# 💬 Pilih metode
method = st.selectbox("Pilih metode pembelajaran 🧠", ("Neuron", "Hebb", "Perceptron"))

st.divider()
st.markdown("### ✨ Jawab pertanyaan berikut dengan 'Ya' atau 'Tidak':")

# 🩷 Pertanyaan
questions = [
    "Apakah kulit kamu terasa berminyak di siang hari?",
    "Apakah pori-pori wajah kamu terlihat besar?",
    "Apakah kulit kamu terasa kering setelah cuci muka?",
    "Apakah kulit kamu mudah merah atau gatal saat pakai produk baru?",
    "Apakah area wajahmu berbeda (misalnya T-zone berminyak, pipi kering)?"
]

inputs = [1 if st.radio(q, ["Tidak", "Ya"]) == "Ya" else 0 for q in questions]

# 🪄 Prediksi
if st.button("🔍 Prediksi Jenis Kulit"):
    # Inisialisasi model sesuai metode
    if method == "Neuron":
        model = SimpleNN(len(inputs))
    elif method == "Hebb":
        model = HebbModel(len(inputs))
    else:
        model = PerceptronModel(len(inputs))

    result = model.predict(np.array(inputs))

    # Tampilkan hasil
    st.markdown(f"<div class='result-card'><h3>🌟 Jenis Kulit Kamu: {result}</h3></div>", unsafe_allow_html=True)

    # 🎀 Rekomendasi skincare dari recommendation.py
    rec = get_recommendation(result)
    if rec:
        st.markdown("## 💧 Tips Perawatan")
        for perawatan in rec['perawatan']:
            st.write(f"✅ {perawatan}")

        st.markdown("## 🌿 Ingredients yang Direkomendasikan")
        st.write(", ".join(rec['ingredients']))

        st.markdown("## 🚫 Ingredients yang Sebaiknya Dihindari")
        st.write(", ".join(rec['avoid']))
    else:
        st.warning("Belum ada rekomendasi untuk jenis kulit ini 😅")

st.divider()
st.markdown(
    "<p style='text-align:center; color:#aaa;'>Dibuat Oleh Tim 4 — Klasifikasi Jenis Kulit Menggunakan Neuron, Hebb & Perceptron </p>",
    unsafe_allow_html=True
)
