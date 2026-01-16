import streamlit as st
import numpy as np

# Import 3 model
from models.hebb import HebbModel
from models.perceptron import PerceptronModel
from models.neuron import SimpleNN

# Import rekomendasi
from utils.recommendation import get_recommendation

st.set_page_config(page_title="Deteksi Jenis Kulit", page_icon="💆‍♀️", layout="centered")

st.title("💆‍♀️ Aplikasi Deteksi Jenis Kulit Wajah")
st.write("Masukkan kondisi kulit kamu, lalu pilih metode analisis untuk melihat hasil dan rekomendasinya ✨")

# --- Input manual (slider) ---
st.header("🌸 Kondisi Kulitmu Sekarang")

oil_level = st.slider("Seberapa berminyak wajahmu?", 0, 10, 5)
moisture_level = st.slider("Seberapa lembap kulitmu?", 0, 10, 5)
sensitivity = st.slider("Seberapa sensitif kulitmu terhadap produk?", 0, 10, 5)
pore_size = st.slider("Seberapa besar pori-porimu?", 0, 10, 5)
after_wash = st.slider("Setelah cuci muka, kulit terasa kering atau berminyak?", 0, 10, 5)

inputs = np.array([oil_level, moisture_level, sensitivity, pore_size, after_wash])

# --- Pilih metode ---
st.header("🧠 Pilih Metode Analisis")
method = st.radio(
    "Metode yang ingin kamu gunakan:",
    ["Neuron (JST)", "Hebb", "Perceptron"],
    horizontal=True
)

# --- Tombol prediksi ---
if st.button("🔍 Lihat Hasil Analisis"):
    with st.spinner("Menganalisis kondisi kulit kamu..."):
        # Normalisasi input 
        X = inputs / 10  

        # Prediksi berdasarkan metode
        if method == "Hebb":
            model = HebbModel(input_size=len(X))
            # Hebb perlu 'latihan simbolik' sederhana
            X_train = np.array([[0.2, 0.3, 0.4, 0.3, 0.2],
                                [0.8, 0.6, 0.7, 0.8, 0.9],
                                [0.5, 0.5, 0.5, 0.5, 0.5]])
            y_train = np.array([-1, 1, 0])
            model.train(X_train, y_train)
            result = model.predict(X)

        elif method == "Perceptron":
            model = PerceptronModel(input_size=len(X))
            X_train = np.array([[0.2, 0.3, 0.4, 0.3, 0.2],
                                [0.8, 0.6, 0.7, 0.8, 0.9]])
            y_train = np.array([0, 1])
            model.train(X_train, y_train)
            result = model.predict(X)

        else:  # JST
            model = SimpleNN(input_size=len(X))
            X_train = np.array([
                [0.2, 0.3, 0.4, 0.3, 0.2],  # Kering
                [0.5, 0.5, 0.5, 0.5, 0.5],  # Normal
                [0.8, 0.6, 0.7, 0.8, 0.9]   # Berminyak
            ])
            y_train = np.array([[0.2], [0.5], [0.9]])
            model.train(X_train, y_train)
            result = model.predict(X)

        # --- Tampilkan hasil ---
        st.success(f"💡 Jenis kulit kamu: **{result}**")

        # Ambil rekomendasi
        rec = get_recommendation(result)
        st.markdown(f"### 🧴 {rec['deskripsi']}")

        with st.expander("✨ Rekomendasi Perawatan"):
            for step in rec["perawatan"]:
                st.write(f"- {step}")

        with st.expander("🌿 Ingredients yang Cocok"):
            st.write(", ".join(rec["ingredients"]))

        with st.expander("🌿 Ingredients yang perlu dihindari"):
            st.write(", ".join(rec["avoid"]))
