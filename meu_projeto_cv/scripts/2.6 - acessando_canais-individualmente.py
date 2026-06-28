import cv2
import numpy as np


caminho_imagem = "imagens/entrada/lena_top.jpg"
img = cv2.imread(caminho_imagem)


#-- Separando os canais de cores (lembre-se: OpenCV usa BGR)
b,g,r = cv2.split(img)

print(f"Canal Azul (B): {b.shape}, dtype: {b.dtype}")
print(f"Canal Verde (G): {g.shape}, dtype: {g.dtype}")
print(f"Canal Vermelho (R): {r.shape}, dtype: {r.dtype}")

# -- Reunindo os canais de volta em uma imagem
img_reunida = cv2.merge([b,g,r])
img_reunida2 = cv2.merge((b,g,r))

# --- Acessar canal dieratamente (mais eficiente) ---
canal_azul = img[:,:,0]   #  indice 0 = B Canal azul
canal_verde = img[:,:,1]  #  indice 1 = G Canal verde
canal_vermelho = img[:,:,2]  #  indice 2 = R Canal vermelho

# -- Criar imagem mostrando apenas o canal vermelhor ---
img_vermelho = np.zeros_like(img)
img_vermelho[:,:,2] = img[:,:,2]  # Atribuindo apenas o canal vermelho, Mantém só o R, B e G ficam zero


#-- Metodo 1: Janela nativa do opencv ---
cv2.namedWindow("Imagem", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Imagem", 800, 600)
cv2.imshow("Imagem", img_vermelho)


cv2.namedWindow("Imagem 2", cv2.WINDOW_AUTOSIZE)
cv2.imshow("Imagem 2", img_vermelho)

cv2.waitKey(0)
cv2.destroyAllWindows()