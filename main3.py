import cv2

img = cv2.imread("pikachu.png")
startPoinmt = (0,0)
endPoimt = (100,100)
color = (0, 255, 0)
thickmess = 9
img = cv2.line(img, startPoinmt, endPoimt, color, thickmess)
cv2.imshow("1", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
