import cv2

kamera = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

print('Kamera nyala!, tekan tombol q untuk keluar')

while True: 
    berhasil, frame = kamera.read()

    if berhasil: 
        abu_abu = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        detected = face_cascade.detectMultiScale(abu_abu, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        for(x, y, w, h) in detected: 
            cv2.rectangle(frame, (x, y), (x+w, y+h), (250, 250, 0), 2)
            cv2.putText(frame, 'SIGMA', (x + w, y + h), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255,255), 2)
            roi_wajah = frame[y:y+h, x:x+w]
            roi_gray = abu_abu[y:y+h, x:x+w]

            smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.8, minNeighbors=20)

            for(sx, sy, sw, sh) in smiles:
                cv2.rectangle(roi_wajah, (sx, sy), (sx+sw, sy+sh), (0, 0, 255), 2)
                cv2.putText(frame, 'SENYUM GILEE', (x, y - 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255,255), 2)


    # tepi = cv2.Canny(abu_abu, 100, 200)


        cv2.imshow('Tampilkan Kamera Aku', frame)

    if(cv2.waitKey(1) & 0xFF == ord('q')) :
        break

kamera.release()
cv2.destroyAllWindows()