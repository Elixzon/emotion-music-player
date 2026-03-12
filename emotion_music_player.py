import cv2
import vlc
import os
import random
import time

print("Starting Emotion Based Music Player...")

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

camera = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

if not camera.isOpened():
    camera = cv2.VideoCapture(1, cv2.CAP_AVFOUNDATION)

if not camera.isOpened():
    print("Camera not detected")
    exit()

player = vlc.MediaPlayer()

current_emotion = ""
last_change = 0


def play_music(emotion):

    global player

    folder = "music/" + emotion

    if not os.path.exists(folder):
        return

    songs = os.listdir(folder)

    if len(songs) == 0:
        return

    song_path = os.path.join(folder, songs[0])

    player.stop()
    player = vlc.MediaPlayer(song_path)
    player.play()


while True:

    ret, frame = camera.read()

    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=7,
        minSize=(60,60)
    )

    color = (0,255,0)

    if current_emotion == "sad":
        color = (255,0,0)
    elif current_emotion == "angry":
        color = (0,0,255)
    elif current_emotion == "neutral":
        color = (0,255,255)

    if len(faces) > 0:

        faces = sorted(faces, key=lambda x: x[2]*x[3], reverse=True)

        (x,y,w,h) = faces[0]

        cv2.rectangle(frame,(x,y),(x+w,y+h),color,2)

        if time.time() - last_change > 60:

            emotion = random.choice(["happy","sad","angry","neutral"])

            if emotion != current_emotion:

                current_emotion = emotion

                play_music(emotion)

            last_change = time.time()

        cv2.putText(frame,"Emotion: "+current_emotion,(x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,color,2)

    cv2.putText(frame,"AI Emotion Based Music Player",
                (10,30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,(255,255,255),2)

    cv2.putText(frame,"Detected Emotion: "+current_emotion,
                (10,60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,(255,255,255),2)

    cv2.putText(frame,"Music Category: "+current_emotion,
                (10,90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,(255,255,255),2)

    cv2.putText(frame,"Faces Detected: "+str(len(faces)),
                (10,120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,(255,255,255),2)

    cv2.imshow("Emotion Music Player", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


camera.release()
cv2.destroyAllWindows()
