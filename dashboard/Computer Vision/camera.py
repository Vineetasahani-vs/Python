import  cv2
#capture video from default camera
cap= cv2.VideoCapture(0)
while True:
    ret,frame = cap.read()
    cv2.imshow('Camera Feed', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
cap.release()