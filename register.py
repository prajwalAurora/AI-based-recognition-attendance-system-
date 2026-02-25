import cv2
import os

def register_student(student_id, student_name):
    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
# prepare dataset folder
    path = "dataset"
    if not os.path.exists(path):
        os.makedirs(path)
# open webcam
    cam = cv2.VideoCapture(0)
# initialize image counter
    count = 0       
# starting capturing frames
    while True:
        ret, img = cam.read()
# convert frame to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, 1.3, 5)  
# loop Over Detected Faces
        for (x, y, w, h) in faces:
            count += 1
            cv2.imwrite(f"{path}/{student_name}.{student_id}.{count}.jpg",
                        gray[y:y+h, x:x+w])
            cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

        cv2.imshow('Register Face', img)

        if cv2.waitKey(1) == 13 or count >= 50:
            break

    cam.release()
    cv2.destroyAllWindows()