import cv2

img = cv2.imread("images/highway.png", 0)
width = 400
height = 400
dim = (width, height)
resized = cv2.resize(img, dim)

cv2.imshow("Original Image", resized)

flip = cv2.flip(resized, 1)
cv2.imshow("Flip", flip)

flip_01 = cv2.flip(resized, 0)
cv2.imshow("Flip 01", flip_01)

cv2.waitKey(0)
cv2.destroyAllWindows()