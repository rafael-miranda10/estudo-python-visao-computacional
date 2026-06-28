import cv2
import numpy as np

# --- Leitura básica ---
caminho_imagem = "imagens/entrada/lena_top.jpg"
img = cv2.imread(caminho_imagem)

# verificando se a imagem foi carregada corretamente
if img is None:
    raise FileNotFoundError("Não foi possível carregar a imagem. Verifique o caminho e o nome do arquivo.")

# -- Modulos de Leitura ---
img_colorida = cv2.imread(caminho_imagem, cv2.IMREAD_COLOR)  # Leitura colorida BGR 3 canais padrão
img_cinza = cv2.imread(caminho_imagem, cv2.IMREAD_GRAYSCALE)  # Leitura em escala de cinza 1 canal 0-255
img_completa = cv2.imread(caminho_imagem, cv2.IMREAD_UNCHANGED)  # Leitura completa incluindo canal alfa (se houver)

#-- Inspecionando a imagem ---
print(f"Shape (altura, largura, canais): {img.shape}")
print(f"Tipo de dado: {img.dtype}")        # unit8
print(f"Valor mínimo: {img.min()}")        # 0
print(f"Valor máximo: {img.max()}")        # 255
print(f"Total de pixels: {img.size}")      # altura × largura × canais
print(f"Dimensões: {img.ndim}")            # 3 para colorida, 2 para grayscale

# Exemplo de saída:
# Shape (altura, largura, canais): (1080, 1920, 3)
# Tipo de dado: uint8