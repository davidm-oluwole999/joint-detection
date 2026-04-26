import cv2
import mediapipe as mp
mppose= mp.solutions.pose
mpdraw= mp.solutions.drawing_utils
pose=mppose.Pose()
cap=cv2.VideoCapture(0)
while cap.isOpened():
    ret, frame= cap.read()
    if not ret:
        break
    rgbimage= cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output= pose.process(rgbimage)
    if output.pose_landmarks:
        mpdraw.draw_landmarks(frame, output.pose_landmarks, mppose.POSE_CONNECTIONS)
    cv2.imshow('pose', frame)
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()