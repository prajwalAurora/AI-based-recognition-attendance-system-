import cv2
import csv
from datetime import datetime
# for face recognition, we will use the LBPH algorithm provided by OpenCV
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('trainer.yml')
# face Detector using Haar Cascade
faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
# camera input
cam = cv2.VideoCapture(0)
font = cv2.FONT_HERSHEY_SIMPLEX

while True:
    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 100:
            now = datetime.now()
            dtString = now.strftime('%H:%M:%S')

            with open('attendance.csv', 'a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([id, dtString])

            name = str(id)
        else:
            name = "Unknown"
# drawing and display
        cv2.putText(img, name, (x+5, y-5), font, 1, (255,255,255), 2)
        cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)

    cv2.imshow('Attendance', img)

    if cv2.waitKey(1) == 13:
        break
# closing camera
cam.release()
cv2.destroyAllWindows()