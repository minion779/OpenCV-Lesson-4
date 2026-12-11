import cv2
img = cv2.imread("bg.jpg")

startPoint = (750, 420)
endPoint = (500, 220)
color = (225, 0, 0)
thickness = 2
img = cv2.rectangle(img, startPoint, endPoint, color, thickness)
img = cv2.rectangle(img, (650, 420),  (600, 330), (225, 0, 0), 2)
img = cv2.rectangle(img, (550, 320),  (580, 290), (225, 0, 0), 2)
img = cv2.rectangle(img, (750, 320),  (620, 370), (225, 0, 0), 2)
cv2.imshow("1", img)






















cv2.waitKey(0)
cv2.destroyAllWindows()