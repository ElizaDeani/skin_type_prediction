def get_recommendation(skin_type):
    """
    Mengembalikan rekomendasi perawatan dan bahan skincare 
    berdasarkan hasil prediksi jenis kulit.
    """

    recommendations = {
        "Kering": {
            "deskripsi": "Kulitmu cenderung terasa kencang, kasar, atau mengelupas. Perlu hidrasi ekstra.",
            "perawatan": [
                "Gunakan pembersih wajah lembut tanpa alkohol.",
                "Gunakan toner hydrating (mengandung hyaluronic acid atau glycerin).",
                "Gunakan moisturizer dengan tekstur krim tebal sebelum tidur.",
                "Gunakan sunscreen minimal SPF 30 setiap hari."
            ],
            "ingredients": [
                "Hyaluronic Acid",
                "Ceramide",
                "Glycerin",
                "Shea Butter",
                "Aloe Vera"
            ],
            "avoid": [
                "Alcohol Denat",
                "Salicylic Acid berlebihan",
                "Clay Mask terlalu sering",
                "Fragrance"
            ]
        },

        "Berminyak": {
            "deskripsi": "Kulitmu menghasilkan sebum berlebih, tampak mengkilap, dan rentan berjerawat.",
            "perawatan": [
                "Gunakan pembersih wajah berbasis gel atau foam.",
                "Gunakan toner yang mengandung BHA atau witch hazel.",
                "Gunakan pelembap ringan berbasis gel (oil-free).",
                "Gunakan clay mask 1-2x seminggu."
            ],
            "ingredients": [
                "Niacinamide",
                "Salicylic Acid",
                "Tea Tree Oil",
                "Zinc PCA",
                "Green Tea Extract"
            ],
            "avoid": [
                "Coconut oil",
                "Lanolin",
                "Petrolatum",
                "Heavy silicone-based moisturizers"
            ]
        },

        "Normal": {
            "deskripsi": "Kulitmu seimbang — tidak terlalu berminyak dan tidak terlalu kering.",
            "perawatan": [
                "Gunakan pembersih ringan tanpa alkohol.",
                "Gunakan pelembap ringan di pagi dan malam hari.",
                "Gunakan sunscreen setiap pagi.",
                "Eksfoliasi lembut seminggu sekali."
            ],
            "ingredients": [
                "Vitamin E",
                "Panthenol (B5)",
                "Aloe Vera",
                "Hyaluronic Acid"
            ],
            "avoid":[
                "Alkohol denat (karena bisa mengeringkan kulit kalau digunakan berlebihan)",
                "fragrance (bisa memicu iritasi bagi sebagian orang)",
                "Produk terlalu aktif seperti exfoliating acid tinggi (AHA/BHA > 10%)",
                "Produk dengan esensial oil beraroma kuat (misalnya citrus,peppermint,lavender)"
            ]
        },

        "Kombinasi": {
            "deskripsi": "Kulitmu berminyak di area T-zone (dahi, hidung, dagu) dan kering di area pipi.",
            "perawatan": [
                "Gunakan pembersih lembut untuk area kering dan foam cleanser di T-zone.",
                "Gunakan dua jenis pelembap: ringan untuk T-zone, tebal untuk pipi.",
                "Gunakan masker berbeda di area wajah (multi-masking).",
                "Gunakan sunscreen dengan tekstur ringan."
            ],
            "ingredients": [
                "Niacinamide",
                "Hyaluronic Acid",
                "Green Tea",
                "Jojoba Oil"
            ],
            "avoid": [
                "Heavy oils di area T-zone",
                "Produk dengan kandungan alkohol tinggi",
                "Scrub kasar"
            ]
        },
        "Kulit Sensitif": {
            "tips": [
                "Gunakan produk tanpa pewangi dan pewarna.",
                "Coba patch test sebelum memakai produk baru.",
                "Gunakan bahan yang menenangkan seperti oat atau aloe vera."
            ],
            "recommended": [
                "Aloe Vera",
                "Centella Asiatica",
                "Oat Extract",
                "Panthenol"
            ],
            "avoid": [
                "Essential oils (peppermint, citrus)",
                "Fragrance",
                "Alcohol",
                "Strong acids (AHA/BHA tinggi)"
            ]
        }
    }

    # fallback jika hasil prediksi tidak ditemukan
    return recommendations.get(skin_type, {
        "deskripsi": "Jenis kulit tidak dikenali.",
        "perawatan": ["Coba masukkan kembali nilai input dengan lebih teliti."],
        "ingredients": []
    })
