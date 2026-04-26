import cv2
capture= cv2.VideoCapture('video.avi')
carcascade= cv2.CascadeClassifier('cars.xml')
while True:
    ret, frame= capture.read()
    grey= cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars= carcascade.detectMultiScale(grey, 1.1 ,1)
    for (x,y,w,h) in cars:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255, 0, 0), 2)
    cv2.imshow('video', frame)
    if cv2.waitKey(33) == 27:
        break
cv2.destroyAllWindows()