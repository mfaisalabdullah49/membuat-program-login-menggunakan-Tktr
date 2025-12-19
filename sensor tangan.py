import cv2  # Untuk akses kamera
import mediapipe as mp  # Untuk deteksi tangan
import pyttsx3  # Untuk text-to-speech
import numpy as np  # Untuk operasi array

# Inisialisasi MediaPipe untuk deteksi tangan
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.5)
mp_draw = mp.solutions.drawing_utils

# Inisialisasi text-to-speech
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Kecepatan bicara

def speak_text(text):
    """Fungsi untuk membacakan teks dengan suara."""
    engine.say(text)
    engine.runAndWait()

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
            for hand_index, hand_landmarks in enumerate(results.multi_hand_landmarks):
                hand_label = results.multi_handedness[hand_index].classification[0].label  # Kiri atau kanan
                
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                if hand_label == 'Left':  # Tangan kiri
                    left_hand_text = "Nama Faisal, mahasiswa UNJAYA."
                    cv2.putText(frame, left_hand_text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                    speak_text(left_hand_text)  # Bacakan suara
                    
                elif hand_label == 'Right':  # Tangan kanan
                    right_hand_text = "Umur 19, terima kasih."
                    cv2.putText(frame, right_hand_text, (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                    speak_text(right_hand_text)  # Bacakan suara
            
            # Tampilkan pesan umum
            cv2.putText(frame, "Gerakan tangan terdeteksi! Gunakan tangan kiri atau kanan.", (10, 150), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        
        cv2.imshow('Deteksi Tangan dengan Suara dan Gestur Sederhana', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    hands.close()
    engine.stop()

if __name__ == "__main__":
    print("Mulai deteksi tangan. Hadapkan tangan kiri atau kanan ke kamera. Tekan 'q' untuk keluar.")
    detect_hands()
