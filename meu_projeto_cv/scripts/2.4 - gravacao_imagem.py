import cv2

# --- Leitura básica ---
caminho_imagem = "imagens/entrada/lena_top.jpg"
img = cv2.imread(caminho_imagem)


# --- Salvar em diferentes formatos ---
cv2.imwrite("imagens/saida/resultado.jpg", img)  # Salvar como JPEG (85% de qualidade padrão)
cv2.imwrite("imagens/saida/resultado.png", img)            # PNG sem perda
cv2.imwrite("imagens/saida/resultado.bmp", img)            # BMP sem compressão

# --- Controlar a qualidade JPEG (0=pior, 100=melhor) ---
cv2.imwrite("imagens/saida/resultado_qualidade_50.jpg", img, [int(cv2.IMWRITE_JPEG_QUALITY), 95])  # Qualidade 95%

# --- Controlar compressão PNG (0=sem compressão, 9=máxima compressão) ---
cv2.imwrite("imagens/saida/comprimida.png", img, [cv2.IMWRITE_PNG_COMPRESSION, 6])

# --- Salvar em formato TIFF (sem compressão) ---
cv2.imwrite("imagens/saida/resultado.tiff", img, [cv2.IMWRITE_TIFF_COMPRESSION, 1])  # Sem compressão

# --- Salvar em formato WebP (com compressão) ---
cv2.imwrite("imagens/saida/resultado.webp", img, [cv2.IMWRITE_WEBP_QUALITY, 80])  # Qualidade 80%

# -- Verificar se fopi salvo com sucesso ---
sucesso = cv2.imwrite("imagens/saida/resultado_salvo.jpg", img)
print("Imagem salva com sucesso!" if sucesso else "Falha ao salvar a imagem.")