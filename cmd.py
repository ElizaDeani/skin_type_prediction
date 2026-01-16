import numpy as np
from models.hebb import HebbModel
from models.perceptron import PerceptronModel
from models.neuron import SimpleNN
from utils.recommendation import get_recommendation 

def main():
    print("💆‍♀️ Skin Type Prediction App - CLI Version 🌿\n")

    # Pilih metode
    print("Pilih metode pembelajaran:")
    print("1. Neuron")
    print("2. Hebb")
    print("3. Perceptron")
    choice = input("Masukkan nomor metode (1/2/3): ").strip()

    if choice == "1":
        method = "Neuron"
    elif choice == "2":
        method = "Hebb"
    elif choice == "3":
        method = "Perceptron"
    else:
        print("Pilihan tidak valid. Default: Neuron")
        method = "Neuron"

    print(f"\nMetode terpilih: {method}\n")

    # Pertanyaan
    questions = [
        "Apakah kulit kamu terasa berminyak di siang hari?",
        "Apakah pori-pori wajah kamu terlihat besar?",
        "Apakah kulit kamu terasa kering setelah cuci muka?",
        "Apakah kulit kamu mudah merah atau gatal saat pakai produk baru?",
        "Apakah area wajahmu berbeda (misalnya T-zone berminyak, pipi kering)?"
    ]

    inputs = []
    for q in questions:
        while True:
            ans = input(q + " (Ya/Tidak): ").strip().lower()
            if ans in ["ya", "tidak"]:
                inputs.append(1 if ans == "ya" else 0)
                break
            else:
                print("Jawaban harus 'Ya' atau 'Tidak'.")

    # Inisialisasi model sesuai metode
    if method == "Neuron":
        model = SimpleNN(len(inputs))
    elif method == "Hebb":
        model = HebbModel(len(inputs))
    else:  
        model = PerceptronModel(len(inputs))

    # Prediksi
    result = model.predict(np.array(inputs))
    print(f"\n🌟 Jenis Kulit Kamu: {result}\n")

    # Rekomendasi skincare
    rec = get_recommendation(result)
    if rec:
        print("💧 Tips Perawatan:")
        for perawatan in rec['perawatan']:
            print(f"✅ {perawatan}")

        print("\n🌿 Ingredients yang Direkomendasikan:")
        print(", ".join(rec['ingredients']))

        print("\n🚫 Ingredients yang Sebaiknya Dihindari:")
        print(", ".join(rec['avoid']))
    else:
        print("Belum ada rekomendasi untuk jenis kulit ini 😅")

if __name__ == "__main__":
    main()
