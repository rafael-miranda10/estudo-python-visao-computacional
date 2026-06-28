import cv2
import matplotlib.pyplot as plt

img = cv2.imread("imagens/entrada/lena_top.jpg")

#-- Metodo 1: Janela nativa do opencv ---
cv2.imshow("Imagem", img)
cv2.waitKey(0)  # Espera até que uma tecla seja pressionada
cv2.destroyAllWindows()  # Fecha todas as janelas abertas


# -- Metodo 2: Matplotlib (melhor para notebook e analise) ---
# IMPORATNTE: converter de BGR para RGB antes de exibir
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(10, 6))
plt.imshow(img_rgb)
plt.title("Imagem Original")
plt.axis("off")          # Remove eixos
plt.tight_layout()
plt.show()

# --- Exibindo grayscale no matplotlib ---
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
plt.imshow(img_gray, cmap="gray")   # cmap="gray" é obrigatório!
plt.show()