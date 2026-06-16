import cv2

cap = cv2.VideoCapture(0)

while cap.isOpened():
    _,frame = cap.read()
    flip = cv2.flip(frame,1)
    cv2.imshow("Live", frame)
    cv2.imshow("Flip", flip)

    if cv2.waitKey(10) == ord('q'):
        break

cv2.destroyAllWindows()