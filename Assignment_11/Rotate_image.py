import cv2

img = cv2.imread("images/highway.png")
row = img.shape[1]
col = img.shape[0]

center = (col//2, row//2)
angle = 0

r = cv2.getRotationMatrix2D(center, angle, 1)

rotate = cv2.warpAffine(img, r, (col,row))

cv2.imshow("rotate", rotate)
cv2.waitKey(0)
cv2.destroyAllWindows()