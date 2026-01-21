# =====================================================
# AI CHATBOT CUACA CERDAS & EDUKATIF (IMPROVED)
# Metode  : Rule-Based + Intent Recognition Sederhana
# Tujuan : Lebih memahami variasi bahasa pengguna
# =====================================================

def deteksi_intent(user_input):
    """
    Fungsi untuk mendeteksi maksud (intent) pengguna
    berdasarkan kumpulan kata kunci
    """

    intent = {
        "cuaca": ["cuaca", "kondisi", "udara", "langit"],
        "suhu": ["suhu", "panas", "dingin", "derajat"],
        "hujan": ["hujan", "gerimis", "badai"],
        "angin": ["angin", "hembusan"],
        "kelembapan": ["lembap", "kelembapan", "udara lembab"],
        "aktivitas": ["aktivitas", "keluar", "pergi", "jalan"],
        "edukasi": ["edukasi", "penjelasan", "belajar"],
        "sapaan": ["halo", "hai", "pagi", "siang"],
        "terima_kasih": ["terima kasih", "makas"]
    }

    for key, keywords in intent.items():
        for kata in keywords:
            if kata in user_input:
                return key

    return "tidak_diketahui"


def chatbot_cuaca():

    # Data cuaca simulasi
    cuaca = {
        "kondisi": "cerah berawan",
        "suhu": 30,
        "kelembapan": 70,
        "angin": 12,
        "hujan": False
    }

    print("==============================================")
    print(" AI CHATBOT CUACA CERDAS & EDUKATIF ")
    print(" Ketik 'exit' untuk keluar ")
    print("==============================================")

    while True:
        user_input = input("\nUser: ").lower()

        if user_input == "exit":
            print("Chatbot: Terima kasih, semoga harimu menyenangkan.")
            break

        intent = deteksi_intent(user_input)

        # ------------------------------
        # Respon berdasarkan intent
        # ------------------------------
        if intent == "sapaan":
            print("Chatbot: Halo! Mau tahu cuaca hari ini?")

        elif intent == "cuaca":
            print(f"Chatbot: Cuaca hari ini {cuaca['kondisi']}.")
            print("Chatbot: Informasi ini membantu perencanaan aktivitas.")

        elif intent == "suhu":
            print(f"Chatbot: Suhu saat ini sekitar {cuaca['suhu']}°C.")
            if cuaca["suhu"] >= 30:
                print("Chatbot: Cuaca cukup panas, minum air yang cukup ya.")

        elif intent == "hujan":
            if cuaca["hujan"]:
                print("Chatbot: Ada kemungkinan hujan hari ini.")
            else:
                print("Chatbot: Tidak ada potensi hujan hari ini.")

        elif intent == "angin":
            print(f"Chatbot: Kecepatan angin sekitar {cuaca['angin']} km/jam.")

        elif intent == "kelembapan":
            print(f"Chatbot: Kelembapan udara sekitar {cuaca['kelembapan']}%.")
            print("Chatbot: Kelembapan tinggi membuat udara terasa lebih panas.")

        elif intent == "aktivitas":
            if cuaca["hujan"]:
                print("Chatbot: Sebaiknya aktivitas di luar ruangan dikurangi.")
            elif cuaca["suhu"] > 29:
                print("Chatbot: Gunakan pelindung dari sinar matahari saat keluar.")
            else:
                print("Chatbot: Cuaca cukup nyaman untuk beraktivitas.")

        elif intent == "edukasi":
            print("Chatbot: Edukasi Cuaca")
            print("- Cuaca adalah kondisi udara pada waktu tertentu.")
            print("- Informasi cuaca penting untuk keselamatan.")
            print("- Perubahan iklim memengaruhi pola cuaca.")

        elif intent == "terima_kasih":
            print("Chatbot: Sama-sama, senang bisa membantu 😊")

        else:
            print("Chatbot: Maaf, saya belum memahami maksud kamu.")
            print("Chatbot: Coba tanyakan tentang cuaca, suhu, atau hujan.")


# Jalankan chatbot
chatbot_cuaca()
