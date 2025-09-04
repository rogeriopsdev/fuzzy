import cv2
import numpy as np

img =cv2.imread('img/Seya_Shiryu.png')
img[0,0]=(255,0,0)
for i in range(len(img)):
    for j in range(len(img[i])):
        print(img[i][j])
        cor =img[i][j]
        if np.array_equal(cor,[0,128,0]):
            img[i][j]=(53,41,223)
        if np.array_equal(cor, [0, 255, 255]):
            img[i][j] = (45, 100, 255)

cv2.imshow("Outra Abordagem",img)
print("Altura", img.shape[0])
print("largura", img.shape[1])
print("canais", img.shape[2])
cv2.waitKey(0)
