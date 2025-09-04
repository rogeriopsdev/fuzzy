import cv2 # importando a classe cv2 da biblioteca opencv

img = cv2.imread('img/fundo.png') #criandio uma variável para armazenar o endereço da imagem
# . ponto de instanciação , que chama o métoda da classe cv2
img[0:10,0:10]=(0,0,255)
img[0:10,10:20]=(0,255,255)
img[0:10,20:30]=(50,55,255)
img[10:20,30:40]=(210,55,255)
cv2.imshow('Aula01',img)
print("Altura", img.shape[0])
print("Largura", img.shape[1])
print("Canais", img.shape[2])
cv2.waitKey(0)