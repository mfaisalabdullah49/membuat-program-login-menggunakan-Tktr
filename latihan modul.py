import cv2  # Untuk akses kamera
import mediapipe as mp  # Untuk deteksi tangan
import pyttsx3  # Untuk text-to-speech
import numpy as np  # Untuk operasi array

# Inisialisasi MediaPipe untuk deteksi tangan
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.5)
mp_draw = mp.solutions.drawing_utils

# Inisialisasi text-to-speech
engine = pyttsx3.init()  # Inisialisasi engine suara
engine.setProperty('rate', 150)  # Kecepatan bicara (150 kata per menit)

def speak_text(text):
    """Fungsi untuk membacakan teks dengan suara."""
    engine.say(text)  # Masukkan teks ke engine
    engine.runAndWait()  # Jalankan suara

def detect_hands():
    cap = cv2.VideoCapture(0)  # Akses webcam

    if not cap.isOpened():
        print("Error: Tidak bisa membuka kamera.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Tidak bisa membaca frame.")
            break

        frame = cv2.flip(frame, 1)  # Flip untuk tampilan alami
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)

        if results.multi_hand_landmarks:  # Jika tangan terdeteksi
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                # Pesan perkenalan diri yang lebih panjang (banyak kata)
                introduction_text = """
                halo nama saya muhammad paisal abdullah mahasiswa unjya prodi informatika
                usia 19 tahun anak 2
                """
                
                # Tampilkan teks di layar
                cv2.putText(frame, "Tangan terdeteksi! Membacakan perkenalan...", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, introduction_text, (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
                
                # Bacakan teks dengan suara (hanya sekali per deteksi untuk menghindari loop berulang)
                speak_text(introduction_text)
        
        cv2.imshow('Deteksi Tangan dengan Suara', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    hands.close()
    engine.stop()  # Hentikan engine suara

if __name__ == "__main__":
    print("Mulai deteksi tangan. Hadapkan tangan Anda ke kamera. Tekan 'q' untuk keluar.")
    detect_hands()
