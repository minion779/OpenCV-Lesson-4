import cv2

img = cv2.imread("pikachu.png")
centerCoords = (120,50)
radius = 20
color = (255, 0, 0)
thickness = 2
img = cv2.circle(img, centerCoords, radius, color, thickness)
cv2.imshow("1", img)
thickness = -112356717
img = cv2.circle(img, centerCoords, radius, color, thickness)
cv2.imshow("7", img)

cv2.waitKey(0)
cv2.destroyAllWindows()