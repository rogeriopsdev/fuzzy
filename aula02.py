import cv2

img = cv2.imread('img/img.jpg')

verde =(35, 198, 149)
laranja =(18, 88, 229)
roxo =(94, 53, 88)
img[85:105,125:147]=laranja
cv2.imshow('Shiryu', img)
print("Altura", img.shape[0])
print("largura", img.shape[1])
print("canais", img.shape[2])
cv2.waitKey(0)
