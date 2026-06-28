import cv2
import numpy as np

caminho_imagem = "imagens/entrada/lena_top.jpg"
img = cv2.imread(caminho_imagem)


# -- Acessar pixel individualmente  ---
# Notação: img[linha, coluna] ou img[y, x]
pixel = img[100, 100]  # Acessa o pixel na linha 100, coluna 100 -> Array BGR[B, G, R]
print(f"Pixel na posição (100, 100): B={pixel[0]}, G={pixel[1]}, R={pixel[2]}")

# Acessr canal especifico de um pixel
canal_azul = img[100, 200, 0] 
canal_verde = img[100, 200, 1] 
canal_vermelho = img[100, 200, 2] 


# --- Modificar pixel individual ---
img[100, 200] = [0, 255, 0]  # Deixa o pixel na posição (100, 200) verde puro (B=0, G=255, R=0)

# --- Operações aritiméticas com pixels em toda a imagem ---
img_mais_brilho = cv2.add(img, 50) #Adicionar 50 a todos os pixels (satura em 255)
img_menos_brilho = cv2.subtract(img, 50) #Subtrair 50 a todos os pixels (satura em 0)

cv2.namedWindow("Imagem com mais brilho", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem com mais brilho", img_mais_brilho)
cv2.namedWindow("Imagem com menos brilho", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem com menos brilho", img_menos_brilho)

# CUIDADE: operação com numpy pode gerar overflow circular!
img_errada = img + 50  # Adiciona 50 a todos os pixels (overflow circular)
img_correta = cv2.add(img, 50)  # Adiciona 50 a todos os pixels (satura em 255)

cv2.namedWindow("Imagem errada", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem errada", img_errada)
cv2.namedWindow("Imagem correta", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem correta", img_correta)

# --- Operações lógicas (úteis para máscaras) ---
mascara = np.zeros_like(img)
cv2.circle(mascara, (img.shape[1]//2, img.shape[0]//2), 100, (255, 255, 255), -1)  # Desenha um círculo branco no centro da máscara
img_mascarada = cv2.bitwise_and(img, mascara)  # Aplica a máscara na imagem original

cv2.namedWindow("Imagem mascarada", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem mascarada", img_mascarada)

# --- Blend de duas imagens ---
img2 = cv2.imread("imagens/entrada/len_full.jpg")
if img2 is None:
    raise FileNotFoundError("Não foi possível carregar a imagem de entrada: imagens/entrada/len_full.jpg")

img2 = cv2.resize(img2, (img.shape[1], img.shape[0]))  # mesma dimensão

alpha = 0.6  # peso da primeira imagem
beta  = 0.4  # peso da segunda
blend = cv2.addWeighted(img, alpha, img2, beta, 0)

cv2.namedWindow("Imagem blendada", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem blendada", blend)
cv2.waitKey(0)
cv2.destroyAllWindows()