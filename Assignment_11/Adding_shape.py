import cv2
import numpy as np

img = cv2.imread("images/highway.png")

cv2.line(img, (0,0), (150,150), (250,0,0), 2)
cv2.rectangle(img, (200,150), (250,300), (0,255,0), 3)
cv2.circle(img, (300,75), 70,(255,0,255), 3)

pts_polygon = np.array([[100,50],[100,300],[500,50],[500,300]], np.int32)
cv2.polylines(img, [pts_polygon], True, (0,255,255), 3)

font = cv2.FONT_HERSHEY_DUPLEX
cv2.putText(img, 'HELLO!', (10,500), font, 3, (200,255,255), 8, cv2.LINE_AA)

width = 400
height = 400
dim = (width, height)
resized = cv2.resize(img, dim)

cv2.imshow('Resize', resized)
cv2.waitKey(0)
cv2.destroyAllWindows()