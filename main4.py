import cv2

img = cv2.imread("pikachu.png")

text = "Hi Hello"
pos = (150, 150)
font = cv2.FONT_HERSHEY_SIMPLEX
fontScale = 1
color = (255, 0, 0)
thickness = 2

img = cv2.putText(img, text, pos, font, fontScale, color, thickness)

cv2.imshow("qj", img)

cv2.waitKey(0)
cv2.destroyAllWindows()