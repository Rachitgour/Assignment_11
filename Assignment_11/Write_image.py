import cv2

img = cv2.imread("images/highway.png", 1)

cv2.imshow("window", img)
cv2.imwrite('images/car.png', img)
cv2.waitKey(0)
cv2.destroyAllWindows()