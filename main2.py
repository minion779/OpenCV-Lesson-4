import cv2

img = cv2.imread("pikachu.png")
startPoint = (5,5)
endPoint = (220, 220)
color = (225, 0, 0)
thickness = 2
img = cv2.rectangle(img, startPoint, endPoint, color, thickness)
cv2.imshow("1", img)
thickness = -1
img = cv2.rectangle(img, startPoint, endPoint, color, thickness)
cv2.imshow("7", img)

cv2.waitKey(0)
cv2.destroyAllWindows()