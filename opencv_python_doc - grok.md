# Documentação Detalhada: Introdução ao Processamento de Imagens com OpenCV e Python

Esta documentação é um guia prático e completo para iniciantes que desejam aprender OpenCV usando Python. Cada seção inclui explicações teóricas, comandos de instalação/configuração, exemplos de código executáveis e dicas práticas.

**Pré-requisitos:**
- Conhecimento básico de Python (listas, funções, loops).
- Computador com Windows, Linux ou macOS.

---

## 1. Configurar Ambiente Python, OpenCV, VS Code e Local Env

### 1.1 Instalação do Python
- Baixe a versão mais recente (recomendado: 3.10 ou superior) em [python.org](https://www.python.org).
- Durante a instalação, marque **"Add Python to PATH"**.

Verifique:
```bash
python --version
pip --version


## 1.2 Criar Ambiente Virtual (Virtual Environment)

# No terminal, na pasta do projeto
python -m venv .venv

# Ativar no Windows
.venv\Scripts\activate

# Ativar no Linux/macOS
source .venv/bin/activate

## 1.3 Instalar OpenCV e dependências

pip install opencv-python numpy matplotlib
# Para versão com contrib (mais funcionalidades)
# pip install opencv-contrib-python

## 1.4 Configurar VS Code

Instale o VS Code.
Extensões recomendadas:
Python (Microsoft)
Pylance
Jupyter
Markdown All in One

Abra a pasta do projeto → Ctrl+Shift+P → "Python: Select Interpreter" → Escolha o .venv.
Crie um arquivo test_opencv.py:

import cv2
print(cv2.__version__)

Pressione F5 para rodar.
Dica: Use o terminal integrado do VS Code (`Ctrl+``).

## 2. Entender Imagens como Matrizes, Canais RGB/BGR e Leitura/Gravação
Conceitos Básicos

Uma imagem é uma matriz NumPy (altura × largura × canais).
OpenCV usa ordem BGR (Blue-Green-Red) por padrão, diferente do RGB comum em outras bibliotecas.
Imagem em tons de cinza: 2D (altura × largura).
Imagem colorida: 3D (altura × largura × 3).

Exemplo: Leitura, Visualização e Gravação


import cv2
import numpy as np
import matplotlib.pyplot as plt

# Ler imagem
img = cv2.imread('imagem.jpg')  # Retorna None se falhar
if img is None:
    print("Erro ao carregar imagem")
    exit()

print("Shape:", img.shape)      # (altura, largura, canais)
print("Dtype:", img.dtype)      # uint8 (0-255)

# Mostrar com OpenCV (janela)
cv2.imshow('Imagem Original', img)
cv2.waitKey(0)                  # Espera tecla
cv2.destroyAllWindows()

# Converter BGR → RGB para matplotlib
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Mostrar com matplotlib
plt.imshow(img_rgb)
plt.title('Imagem em RGB')
plt.show()

# Gravar
cv2.imwrite('saida.jpg', img)
cv2.imwrite('saida.png', img, [cv2.IMWRITE_PNG_COMPRESSION, 9])

Dica: Sempre verifique se cv2.imread retornou algo diferente de None.

## 3. Operações Básicas em Pixels, Recorte, Resize e Rotação
3.1 Acesso e Manipulação de Pixels

img = cv2.imread('imagem.jpg')

# Pixel específico (BGR)
pixel = img[100, 50]
print("Pixel (B,G,R):", pixel)

# Modificar região
img[100:200, 50:150] = [0, 255, 0]  # Verde

# Copiar região
roi = img[100:300, 100:400].copy()

## 3.2 Recorte (Cropping)

# [y_inicio:y_fim, x_inicio:x_fim]
cropped = img[100:400, 200:600]
cv2.imwrite('cortada.jpg', cropped)

## 3.3 Redimensionamento (Resize)
# Por dimensões
resized = cv2.resize(img, (800, 600))  # (largura, altura)

# Por fator de escala
resized2 = cv2.resize(img, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

# Interpolação: INTER_LINEAR (padrão), INTER_CUBIC (melhor qualidade), INTER_AREA (redução)



## 3.4 Rotação

altura, largura = img.shape[:2]
centro = (largura//2, altura//2)

# Matriz de rotação
M = cv2.getRotationMatrix2D(centro, 45, 1.0)  # ângulo, escala
rotated = cv2.warpAffine(img, M, (largura, altura))

cv2.imshow('Rotacionada', rotated)
cv2.waitKey(0)

## 4. Espaço de Cores, Grayscale, HSV e Por Que Isso Importa
Por que mudar espaço de cores?

Grayscale: Reduz processamento (1 canal), bom para detecção de bordas.
HSV: Separa matiz (cor), saturação e valor (brilho). Excelente para segmentação por cor.


img = cv2.imread('imagem.jpg')

# Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('Grayscale', gray)

# HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Extrair canais
h, s, v = cv2.split(hsv)

# Reconstruir
hsv_reconstruido = cv2.merge([h, s, v])

# Exemplo: Filtrar cor (vermelho)
lower_red = np.array([0, 50, 50])
upper_red = np.array([10, 255, 255])
mask = cv2.inRange(hsv, lower_red, upper_red)

Outros espaços úteis: LAB, YCrCb.

## 5. Histogramas e Equalização
Histograma

import matplotlib.pyplot as plt

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Calcular histograma
hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

plt.figure()
plt.title("Histograma")
plt.xlabel("Intensidade")
plt.ylabel("Quantidade de pixels")
plt.plot(hist)
plt.show()

# Equalização (melhora contraste)

# Equalização simples
eq = cv2.equalizeHist(gray)

# CLAHE (melhor para imagens com variação local)
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
clahe_eq = clahe.apply(gray)

## 6. Manipulação de Arquivos e Pipeline Simples de Entrada/Saída

import os
import glob

# Listar imagens
imagens = glob.glob('imagens/*.jpg')

for caminho in imagens:
    img = cv2.imread(caminho)
    if img is None:
        continue
    
    # Processamento
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (640, 480))
    
    # Nome de saída
    nome_saida = os.path.join('processadas', os.path.basename(caminho))
    cv2.imwrite(nome_saida, resized)
    print(f"Processada: {nome_saida}")


Pipeline recomendado:

Ler imagem
Pré-processamento (resize, filtro)
Análise/transformação
Salvar resultado + log

## 7. Mini-Exercício: Várias Transformações na Mesma Imagem

Crie um script transformacoes.py:

import cv2
import numpy as np

img = cv2.imread('imagem.jpg')

# 1. Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 2. Resize
resized = cv2.resize(img, (800, 600))

# 3. Rotação 90°
altura, largura = img.shape[:2]
M = cv2.getRotationMatrix2D((largura//2, altura//2), 90, 1)
rotated = cv2.warpAffine(img, M, (largura, altura))

# 4. Equalização + HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)
v_eq = cv2.equalizeHist(v)
hsv_eq = cv2.merge([h, s, v_eq])
enhanced = cv2.cvtColor(hsv_eq, cv2.COLOR_HSV2BGR)

# 5. Recorte central
h, w = img.shape[:2]
cropped = img[h//4:3*h//4, w//4:3*w//4]

# Mostrar todas
cv2.imshow('Original', img)
cv2.imshow('Gray', gray)
cv2.imshow('Resized', resized)
cv2.imshow('Rotated', rotated)
cv2.imshow('Enhanced', enhanced)
cv2.imshow('Cropped', cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Salvar tudo
cv2.imwrite('resultados/gray.jpg', gray)
cv2.imwrite('resultados/enhanced.jpg', enhanced)

Desafio extra:

Adicione um filtro Gaussiano (cv2.GaussianBlur).
Crie uma colagem das imagens transformadas usando np.hstack/np.vstack.


## Próximos Passos Recomendados

Estude detecção de bordas (Canny), contornos e máscaras.
Aprenda tracking e detecção de objetos.
Explore cv2.VideoCapture para vídeos.

Repositório sugerido: Crie uma pasta opencv-tutorial e versionamento com Git.
Qualquer dúvida ou desejo de expansão em alguma seção (ex: vídeo, tracking, deep learning com OpenCV), é só pedir!