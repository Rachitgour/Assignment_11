import cv2

vid = cv2.VideoCapture("videos/test_video.mp4")

while vid.isOpened():
    _,frame = vid.read()

    cv2.imshow("Video", frame)

    if cv2.waitKey(50) == ord('q'):
        break

vid.release()
cv2.destroyAllWindows()