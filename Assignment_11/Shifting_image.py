import cv2
import numpy as np

img = cv2.imread("images/highway.png")
width = 400
height = 400
dim = (width, height)
resized = cv2.resize(img, dim)

column = resized.shape[1]
row = resized.shape[0]

s = np.float32([(1,0,150),(0,1,70)])

shifted = cv2.warpAffine(resized, s, (column,row))

cv2.imshow("Original", resized)
cv2.imshow("Shifted", shifted)
cv2.waitKey(0)
cv2.destroyAllWindows()