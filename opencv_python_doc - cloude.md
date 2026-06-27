# Documentação OpenCV com Python
## Guia Completo: Do Ambiente ao Pipeline de Visão Computacional

---

## Sumário

1. [Configuração do Ambiente](#1-configuração-do-ambiente)
2. [Imagens como Matrizes](#2-imagens-como-matrizes)
3. [Operações em Pixels, Recorte, Resize e Rotação](#3-operações-em-pixels-recorte-resize-e-rotação)
4. [Espaços de Cores](#4-espaços-de-cores)
5. [Histogramas e Equalização](#5-histogramas-e-equalização)
6. [Manipulação de Arquivos e Pipeline](#6-manipulação-de-arquivos-e-pipeline)
7. [Mini-Exercício: Pipeline Completo](#7-mini-exercício-pipeline-completo)

---

## 1. Configuração do Ambiente

### 1.1 Instalando Python

Baixe o Python 3.10+ em [python.org](https://python.org). Durante a instalação no Windows, marque **"Add Python to PATH"**.

Verifique a instalação:
```bash
python --version
# Python 3.11.x
```

### 1.2 Criando e Ativando o Ambiente Virtual

Sempre use um ambiente virtual para isolar dependências de projeto:

```bash
# Criando o projeto
mkdir meu_projeto_cv
cd meu_projeto_cv

# Criando o ambiente virtual
python -m venv .venv

# Ativando no Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Ativando no Windows (CMD)
.venv\Scripts\activate.bat

# Ativando no macOS / Linux
source .venv/bin/activate

# Confirmar que está ativo (o prompt muda para (.venv))
which python   # macOS/Linux
where python   # Windows
```

### 1.3 Instalando OpenCV e Dependências

Com o ambiente virtual ativo:

```bash
pip install opencv-python          # OpenCV principal (sem GUI extra)
pip install opencv-contrib-python  # Versão completa (inclui módulos extras)
pip install numpy                  # Manipulação de arrays (dependência do OpenCV)
pip install matplotlib             # Visualização de gráficos e histogramas
pip install Pillow                 # Suporte extra a formatos de imagem

# Salvar dependências do projeto
pip freeze > requirements.txt

# Em outro computador, restaurar com:
pip install -r requirements.txt
```

Verifique a instalação:
```python
import cv2
import numpy as np
print(f"OpenCV versão: {cv2.__version__}")
print(f"NumPy versão: {np.__version__}")
```

### 1.4 Configurando o VS Code

**Extensões recomendadas:**
- **Python** (Microsoft) — suporte completo à linguagem
- **Pylance** — IntelliSense avançado
- **Python Image Preview** — pré-visualizar imagens inline

**Selecionando o interpretador correto:**
1. Pressione `Ctrl+Shift+P`
2. Digite `Python: Select Interpreter`
3. Escolha o que contém `.venv`

**Arquivo `.vscode/settings.json` recomendado:**
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "editor.formatOnSave": true,
  "python.formatting.provider": "black",
  "files.autoSave": "afterDelay"
}
```

### 1.5 Estrutura de Projeto Recomendada

```
meu_projeto_cv/
├── .venv/                  # Ambiente virtual (não versionar!)
├── .vscode/
│   └── settings.json
├── imagens/
│   ├── entrada/            # Imagens originais
│   └── saida/              # Imagens processadas
├── scripts/
│   ├── utils.py            # Funções auxiliares
│   └── pipeline.py         # Pipeline principal
├── notebooks/              # Jupyter Notebooks (opcional)
├── requirements.txt
├── .gitignore
└── README.md
```

**Arquivo `.gitignore` mínimo:**
```
.venv/
__pycache__/
*.pyc
imagens/saida/
.DS_Store
```

---

## 2. Imagens como Matrizes

### 2.1 O que é uma Imagem Digitalmente

Uma imagem digital é uma **matriz multidimensional de números inteiros** (normalmente `uint8`, valores de 0 a 255). Cada elemento representa a intensidade de cor de um pixel.

```
Imagem Grayscale (2D):       Imagem Colorida (3D):
                              
┌─────────────────┐          ┌─────────────────────────────────┐
│  45  200  130   │          │ Canal B │ Canal G │ Canal R      │
│  78   12  255   │          │  45  12 │  78  30 │ 130  89      │
│  90  167   34   │          │  ...    │  ...    │  ...         │
└─────────────────┘          └─────────────────────────────────┘
    shape: (3, 3)                  shape: (3, 3, 3)
```

### 2.2 BGR vs RGB: A Diferença Crucial

> **Atenção:** OpenCV usa a ordem **BGR** (Azul, Verde, Vermelho), enquanto a maioria das outras bibliotecas (Matplotlib, Pillow, scikit-image) usa **RGB**.

```
Pixel de cor vermelha pura:
├── No OpenCV (BGR):  [0, 0, 255]   ← B=0, G=0, R=255
└── No Matplotlib (RGB): [255, 0, 0]  ← R=255, G=0, B=0
```

### 2.3 Leitura de Imagens

```python
import cv2
import numpy as np

# --- Leitura básica ---
img = cv2.imread("imagens/entrada/foto.jpg")

# Verificando se a imagem foi carregada
if img is None:
    raise FileNotFoundError("Imagem não encontrada! Verifique o caminho.")

# --- Modos de leitura ---
img_colorida  = cv2.imread("foto.jpg", cv2.IMREAD_COLOR)      # BGR, 3 canais (padrão)
img_cinza     = cv2.imread("foto.jpg", cv2.IMREAD_GRAYSCALE)  # 1 canal, 0-255
img_completa  = cv2.imread("foto.jpg", cv2.IMREAD_UNCHANGED)  # Preserva canal alfa (PNG)

# --- Inspecionando a imagem ---
print(f"Shape (altura, largura, canais): {img.shape}")
print(f"Tipo de dado: {img.dtype}")        # uint8
print(f"Valor mínimo: {img.min()}")        # 0
print(f"Valor máximo: {img.max()}")        # 255
print(f"Total de pixels: {img.size}")      # altura × largura × canais
print(f"Dimensões: {img.ndim}")            # 3 para colorida, 2 para grayscale

# Exemplo de saída:
# Shape (altura, largura, canais): (1080, 1920, 3)
# Tipo de dado: uint8
```

### 2.4 Gravação de Imagens

```python
import cv2

img = cv2.imread("imagens/entrada/foto.jpg")

# --- Salvar em diferentes formatos ---
cv2.imwrite("saida/resultado.jpg", img)            # JPEG padrão (~85% qualidade)
cv2.imwrite("saida/resultado.png", img)            # PNG sem perda
cv2.imwrite("saida/resultado.bmp", img)            # BMP sem compressão

# --- Controlar qualidade JPEG (0=pior, 100=melhor) ---
cv2.imwrite("saida/alta_qualidade.jpg", img, 
            [cv2.IMWRITE_JPEG_QUALITY, 95])

# --- Controlar compressão PNG (0=sem compressão, 9=máxima compressão) ---
cv2.imwrite("saida/comprimida.png", img, 
            [cv2.IMWRITE_PNG_COMPRESSION, 6])

# --- Verificar se foi salvo com sucesso ---
sucesso = cv2.imwrite("saida/resultado.jpg", img)
print("Salvo!" if sucesso else "ERRO ao salvar!")
```

### 2.5 Exibindo Imagens

```python
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("foto.jpg")

# --- Método 1: Janela nativa do OpenCV ---
cv2.imshow("Minha Imagem", img)
cv2.waitKey(0)       # Aguarda qualquer tecla
cv2.destroyAllWindows()

# --- Método 2: Matplotlib (melhor para notebooks e análise) ---
# IMPORTANTE: converter BGR → RGB antes de exibir no matplotlib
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
```

### 2.6 Acessando Canais Individualmente

```python
import cv2
import numpy as np

img = cv2.imread("foto.jpg")

# --- Separar canais (lembre-se: OpenCV usa BGR!) ---
b, g, r = cv2.split(img)

print(f"Canal B - shape: {b.shape}, dtype: {b.dtype}")

# --- Recombinar canais ---
img_recombinada = cv2.merge([b, g, r])

# --- Acessar canal diretamente (mais eficiente) ---
canal_azul  = img[:, :, 0]   # índice 0 = B
canal_verde = img[:, :, 1]   # índice 1 = G
canal_vermelho = img[:, :, 2] # índice 2 = R

# --- Criar imagem mostrando apenas o canal vermelho ---
img_apenas_r = np.zeros_like(img)
img_apenas_r[:, :, 2] = img[:, :, 2]   # Mantém só o R, B e G ficam zero
```

---

## 3. Operações em Pixels, Recorte, Resize e Rotação

### 3.1 Operações em Pixels

```python
import cv2
import numpy as np

img = cv2.imread("foto.jpg")

# --- Acessar pixel individual ---
# Notação: img[linha, coluna]  →  img[y, x]
pixel = img[100, 200]          # Array [B, G, R]
print(f"Pixel (100,200): B={pixel[0]}, G={pixel[1]}, R={pixel[2]}")

# Acessar canal específico de um pixel
valor_azul = img[100, 200, 0]
valor_verde = img[100, 200, 1]
valor_vermelho = img[100, 200, 2]

# --- Modificar pixel individual ---
img[100, 200] = [0, 255, 0]    # Deixa o pixel (100,200) verde puro

# --- Operações aritméticas em toda a imagem ---
img_mais_brilho = cv2.add(img, 50)          # Adiciona 50 a todos os pixels (satura em 255)
img_menos_brilho = cv2.subtract(img, 50)    # Subtrai 50 (satura em 0)

# CUIDADO: operação com NumPy causa overflow circular!
img_errada = img + 50      # 200 + 100 = 44 (errado! overflow circular)
img_correta = cv2.add(img, 50)  # 200 + 100 = 255 (correto, satura)

# --- Operações lógicas (úteis para máscaras) ---
mascara = np.zeros_like(img)
cv2.circle(mascara, (img.shape[1]//2, img.shape[0]//2), 100, (255,255,255), -1)

img_mascarada = cv2.bitwise_and(img, mascara)  # Mantém só a área do círculo

# --- Blend de duas imagens ---
img2 = cv2.imread("foto2.jpg")
img2 = cv2.resize(img2, (img.shape[1], img.shape[0]))  # mesma dimensão

alpha = 0.6  # peso da primeira imagem
beta  = 0.4  # peso da segunda
blend = cv2.addWeighted(img, alpha, img2, beta, 0)
```

### 3.2 Recorte (Crop)

```python
import cv2

img = cv2.imread("foto.jpg")
altura, largura = img.shape[:2]

# --- Sintaxe: img[y_inicio:y_fim, x_inicio:x_fim] ---
# Recortar quadrante superior esquerdo
quadrante_sup_esq = img[0:altura//2, 0:largura//2]

# Recortar área central (20% de margem)
margem_y = int(altura * 0.20)
margem_x = int(largura * 0.20)
centro = img[margem_y:altura-margem_y, margem_x:largura-margem_x]

# Recortar rosto (bounding box conhecida)
x, y, w, h = 150, 80, 200, 250   # x, y, largura, altura da caixa
rosto = img[y:y+h, x:x+w]

# Salvar o recorte
cv2.imwrite("saida/rosto_recortado.jpg", rosto)

print(f"Imagem original: {img.shape}")
print(f"Recorte do rosto: {rosto.shape}")
```

### 3.3 Redimensionamento (Resize)

```python
import cv2

img = cv2.imread("foto.jpg")
altura, largura = img.shape[:2]

# --- Dimensões fixas ---
img_pequena = cv2.resize(img, (320, 240))   # (largura, altura) — ordem inversa ao shape!

# --- Escala percentual (preserva proporção) ---
escala = 0.5
nova_largura = int(largura * escala)
nova_altura  = int(altura  * escala)
img_metade = cv2.resize(img, (nova_largura, nova_altura))

# --- Métodos de interpolação ---
# INTER_NEAREST  → mais rápido, qualidade baixa (pixels quadrados)
# INTER_LINEAR   → padrão, bom custo-benefício (bilinear)
# INTER_CUBIC    → melhor qualidade ao aumentar (bicúbico)
# INTER_LANCZOS4 → melhor qualidade ao reduzir (Lanczos)
# INTER_AREA     → ideal para reduzir imagens

img_aumentada = cv2.resize(img, (largura*2, altura*2), interpolation=cv2.INTER_CUBIC)
img_reduzida  = cv2.resize(img, (largura//4, altura//4), interpolation=cv2.INTER_AREA)

# --- Redimensionar mantendo proporção com largura máxima ---
def resize_proporcional(img, largura_max):
    h, w = img.shape[:2]
    if w <= largura_max:
        return img
    escala = largura_max / w
    return cv2.resize(img, (largura_max, int(h * escala)), 
                      interpolation=cv2.INTER_AREA)

img_web = resize_proporcional(img, 800)
print(f"Resultado: {img_web.shape}")
```

### 3.4 Rotação

```python
import cv2
import numpy as np

img = cv2.imread("foto.jpg")
h, w = img.shape[:2]
centro = (w // 2, h // 2)

# --- Rotação simples (pode cortar bordas) ---
# getRotationMatrix2D(centro, ângulo_graus, escala)
M = cv2.getRotationMatrix2D(centro, 45, 1.0)
img_rotacionada = cv2.warpAffine(img, M, (w, h))
# Ângulo positivo = sentido anti-horário; negativo = horário

# --- Rotações de 90°, 180°, 270° (mais rápidas) ---
img_90  = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
img_180 = cv2.rotate(img, cv2.ROTATE_180)
img_270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# --- Rotação sem cortar bordas ---
def rotacionar_sem_corte(img, angulo):
    h, w = img.shape[:2]
    cx, cy = w // 2, h // 2

    M = cv2.getRotationMatrix2D((cx, cy), angulo, 1.0)

    # Calcular novas dimensões para não cortar
    cos = abs(M[0, 0])
    sen = abs(M[0, 1])
    nova_largura  = int(h * sen + w * cos)
    nova_altura   = int(h * cos + w * sen)

    # Ajustar translação para centralizar
    M[0, 2] += (nova_largura  / 2) - cx
    M[1, 2] += (nova_altura / 2) - cy

    return cv2.warpAffine(img, M, (nova_largura, nova_altura))

img_rot_completa = rotacionar_sem_corte(img, 30)

# --- Flip (espelhamento) ---
img_flip_h = cv2.flip(img, 1)   # Horizontal (espelho)
img_flip_v = cv2.flip(img, 0)   # Vertical (de cabeça para baixo)
img_flip_hv = cv2.flip(img, -1) # Ambos

cv2.imwrite("saida/rotacao_45.jpg", img_rotacionada)
cv2.imwrite("saida/rotacao_sem_corte.jpg", img_rot_completa)
```

---

## 4. Espaços de Cores

### 4.1 Por Que Diferentes Espaços de Cores Importam

Cada espaço de cores é uma **forma diferente de representar a mesma cor**. A escolha certa pode tornar tarefas de visão computacional muito mais simples:

| Espaço | Uso Principal |
|--------|--------------|
| BGR | Padrão do OpenCV (leitura/gravação) |
| RGB | Exibição humana, Matplotlib, redes neurais |
| Grayscale | Detecção de bordas, processamento simples |
| HSV | Segmentação por cor, rastreamento de objetos |
| LAB | Diferença perceptual de cores, matching |
| YCrCb | Compressão de vídeo (JPEG), detecção de pele |

### 4.2 Conversões de Espaço de Cores

```python
import cv2
import numpy as np

img_bgr = cv2.imread("foto.jpg")

# --- BGR ↔ RGB ---
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
img_bgr_de_volta = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)

# --- BGR → Grayscale ---
img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
# Fórmula interna: gray = 0.114*B + 0.587*G + 0.299*R
# (Verde tem mais peso porque o olho humano é mais sensível a ele)

# --- BGR → HSV ---
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

# --- BGR → LAB ---
img_lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)

# --- BGR → YCrCb ---
img_ycrcb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2YCrCb)
```

### 4.3 Grayscale em Profundidade

```python
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("foto.jpg")

# Método 1: via cvtColor (usa ponderação perceptual)
gray_ponderado = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Método 2: apenas canal verde (aproximação rápida)
gray_verde = img[:, :, 1]

# Método 3: média simples dos canais
gray_media = img.mean(axis=2).astype("uint8")

# Comparação visual
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, img_g, titulo in zip(axes, 
    [gray_ponderado, gray_verde, gray_media],
    ["Ponderado (correto)", "Só Canal Verde", "Média Simples"]):
    ax.imshow(img_g, cmap="gray")
    ax.set_title(titulo)
    ax.axis("off")
plt.tight_layout()
plt.show()
```

### 4.4 HSV: Hue, Saturation, Value

O HSV é ideal para **filtrar objetos por cor** porque separa a **matiz (cor)** da **luminosidade**:

```
H (Hue/Matiz):       0–179 no OpenCV (0=vermelho, 60=verde, 120=azul)
S (Saturation):      0–255 (0=cinza, 255=cor pura)
V (Value/Brilho):    0–255 (0=preto, 255=máximo brilho)
```

```python
import cv2
import numpy as np

img = cv2.imread("foto.jpg")
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# --- Segmentar objetos amarelos ---
# Amarelo em HSV: H≈30, S alto, V alto
baixo_amarelo = np.array([20, 100, 100])
alto_amarelo  = np.array([30, 255, 255])
mascara_amarelo = cv2.inRange(img_hsv, baixo_amarelo, alto_amarelo)
resultado = cv2.bitwise_and(img, img, mask=mascara_amarelo)

# --- Tabela de referência de cores em HSV (OpenCV) ---
cores_hsv = {
    "Vermelho":  [(0, 100, 100),   (10, 255, 255)],   # + (160,100,100)→(180,255,255)
    "Laranja":   [(10, 100, 100),  (20, 255, 255)],
    "Amarelo":   [(20, 100, 100),  (30, 255, 255)],
    "Verde":     [(40, 40, 40),    (80, 255, 255)],
    "Ciano":     [(80, 100, 100),  (100, 255, 255)],
    "Azul":      [(100, 100, 100), (130, 255, 255)],
    "Violeta":   [(130, 100, 100), (160, 255, 255)],
}

# --- Segmentar vermelho (que aparece em dois extremos do Hue) ---
baixo_v1 = np.array([0, 100, 100]);   alto_v1 = np.array([10, 255, 255])
baixo_v2 = np.array([160, 100, 100]); alto_v2 = np.array([180, 255, 255])

mascara_v1 = cv2.inRange(img_hsv, baixo_v1, alto_v1)
mascara_v2 = cv2.inRange(img_hsv, baixo_v2, alto_v2)
mascara_vermelho = cv2.bitwise_or(mascara_v1, mascara_v2)

resultado_vermelho = cv2.bitwise_and(img, img, mask=mascara_vermelho)
cv2.imwrite("saida/objetos_vermelhos.jpg", resultado_vermelho)
```

---

## 5. Histogramas e Equalização

### 5.1 O Que é um Histograma de Imagem

Um histograma mostra a **distribuição de intensidades** na imagem: quantos pixels existem para cada valor de 0 a 255. É a "impressão digital" da exposição e contraste da imagem.

```
Imagem escura:              Imagem bem exposta:         Imagem saturada:
│                           │                           │
│  ████                     │    ▄████▄                 │                ████
│  █████▄                   │  ▄████████▄               │              ▄█████
│  ████████                 │ ▄██████████▄              │             ████████
└──────────────▶            └──────────────▶            └──────────────▶
  0         255               0         255               0         255
  (tudo à esquerda)           (distribuído)               (tudo à direita)
```

### 5.2 Calculando e Plotando Histogramas

```python
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("foto.jpg")
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# --- Histograma de imagem grayscale ---
# calcHist([imagem], [canal], máscara, [bins], [min, max])
hist_gray = cv2.calcHist([img_gray], [0], None, [256], [0, 256])
# hist_gray tem shape (256, 1) — cada posição = contagem de pixels com aquele valor

# --- Histograma de imagem colorida (por canal) ---
cores = ("b", "g", "r")
nomes = ("Azul (B)", "Verde (G)", "Vermelho (R)")

plt.figure(figsize=(14, 5))

# Subplot 1: imagem original
plt.subplot(1, 3, 1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Imagem Original")
plt.axis("off")

# Subplot 2: histograma grayscale
plt.subplot(1, 3, 2)
plt.plot(hist_gray, color="gray")
plt.fill_between(range(256), hist_gray.ravel(), alpha=0.3, color="gray")
plt.title("Histograma Grayscale")
plt.xlabel("Intensidade (0–255)")
plt.ylabel("Contagem de Pixels")
plt.xlim([0, 256])

# Subplot 3: histogramas por canal BGR
plt.subplot(1, 3, 3)
for canal, cor, nome in zip(range(3), cores, nomes):
    hist = cv2.calcHist([img], [canal], None, [256], [0, 256])
    plt.plot(hist, color=cor, label=nome, alpha=0.8)
plt.title("Histograma por Canal (BGR)")
plt.xlabel("Intensidade")
plt.ylabel("Contagem de Pixels")
plt.legend()
plt.xlim([0, 256])

plt.tight_layout()
plt.savefig("saida/histogramas.png", dpi=150)
plt.show()
```

### 5.3 Equalização de Histograma

A equalização redistribui os valores de intensidade para **usar toda a faixa 0–255**, melhorando contraste:

```python
import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("foto.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# --- Equalização simples (global) ---
gray_eq = cv2.equalizeHist(gray)

# --- CLAHE: Equalização Adaptativa por Tiles (melhor resultado) ---
# Evita superamplificação de ruído que a equalização global causa
clahe = cv2.createCLAHE(
    clipLimit=2.0,      # Limita amplificação máxima (evita ruído)
    tileGridSize=(8, 8) # Divide a imagem em grades 8×8 para processar localmente
)
gray_clahe = clahe.apply(gray)

# --- CLAHE em imagem colorida (equalizar só o canal V do HSV) ---
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
img_hsv[:, :, 2] = clahe.apply(img_hsv[:, :, 2])   # Aplica só no canal V (brilho)
img_colorida_eq = cv2.cvtColor(img_hsv, cv2.COLOR_HSV2BGR)

# --- Comparação visual ---
fig, axes = plt.subplots(2, 3, figsize=(15, 8))

imagens = [gray, gray_eq, gray_clahe]
titulos = ["Original", "Equalização Global", "CLAHE (Adaptativa)"]

for i, (im, titulo) in enumerate(zip(imagens, titulos)):
    # Linha superior: imagens
    axes[0, i].imshow(im, cmap="gray")
    axes[0, i].set_title(titulo)
    axes[0, i].axis("off")
    
    # Linha inferior: histogramas correspondentes
    hist = cv2.calcHist([im], [0], None, [256], [0, 256])
    axes[1, i].plot(hist, color="gray")
    axes[1, i].fill_between(range(256), hist.ravel(), alpha=0.4)
    axes[1, i].set_xlim([0, 256])
    axes[1, i].set_xlabel("Intensidade")
    axes[1, i].set_ylabel("Frequência")

plt.tight_layout()
plt.savefig("saida/comparacao_equalizacao.png", dpi=150)
plt.show()

# Salvar resultados
cv2.imwrite("saida/eq_global.jpg", gray_eq)
cv2.imwrite("saida/eq_clahe.jpg", gray_clahe)
cv2.imwrite("saida/eq_colorida.jpg", img_colorida_eq)
```

---

## 6. Manipulação de Arquivos e Pipeline

### 6.1 Leitura de Múltiplas Imagens

```python
import cv2
import os
from pathlib import Path

# --- Carregar todas as imagens de uma pasta ---
def carregar_imagens(pasta, extensoes=(".jpg", ".jpeg", ".png", ".bmp")):
    pasta = Path(pasta)
    imagens = {}
    
    for arquivo in sorted(pasta.iterdir()):
        if arquivo.suffix.lower() in extensoes:
            img = cv2.imread(str(arquivo))
            if img is not None:
                imagens[arquivo.name] = img
                print(f"Carregada: {arquivo.name} → shape: {img.shape}")
            else:
                print(f"AVISO: Não foi possível carregar {arquivo.name}")
    
    return imagens

# Uso
imagens = carregar_imagens("imagens/entrada/")
print(f"\nTotal de imagens carregadas: {len(imagens)}")

# --- Processar em lote ---
for nome, img in imagens.items():
    img_processada = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(f"imagens/saida/gray_{nome}", img_processada)
```

### 6.2 Trabalhando com Glob e Pathlib

```python
import cv2
import glob
from pathlib import Path

# --- Usando glob ---
arquivos_jpg = glob.glob("imagens/entrada/**/*.jpg", recursive=True)
print(f"JPEGs encontrados: {len(arquivos_jpg)}")

# --- Usando Pathlib (recomendado) ---
pasta_entrada = Path("imagens/entrada")
pasta_saida   = Path("imagens/saida")
pasta_saida.mkdir(parents=True, exist_ok=True)   # Cria a pasta se não existir

for arquivo in pasta_entrada.rglob("*.jpg"):
    img = cv2.imread(str(arquivo))
    if img is None:
        continue
    
    # Mantém estrutura de subpastas na saída
    destino = pasta_saida / arquivo.relative_to(pasta_entrada)
    destino.parent.mkdir(parents=True, exist_ok=True)
    
    # Processamento
    img_processada = cv2.resize(img, (640, 480))
    cv2.imwrite(str(destino), img_processada)
    print(f"Processado: {arquivo.name} → {destino}")
```

### 6.3 Pipeline Simples de Entrada/Saída

```python
import cv2
import numpy as np
from pathlib import Path

def preprocessar_imagem(img: np.ndarray) -> np.ndarray:
    """Etapa 1: Pré-processamento básico."""
    # Reduzir para tamanho padrão
    img = cv2.resize(img, (800, 600), interpolation=cv2.INTER_AREA)
    # Suavização leve para reduzir ruído
    img = cv2.GaussianBlur(img, (3, 3), 0)
    return img

def melhorar_contraste(img: np.ndarray) -> np.ndarray:
    """Etapa 2: Melhoria de contraste via CLAHE no canal V."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    hsv[:, :, 2] = clahe.apply(hsv[:, :, 2])
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

def detectar_bordas(img: np.ndarray) -> np.ndarray:
    """Etapa 3: Detecção de bordas."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bordas = cv2.Canny(gray, threshold1=50, threshold2=150)
    # Converter para BGR para manter consistência de pipeline
    return cv2.cvtColor(bordas, cv2.COLOR_GRAY2BGR)

def pipeline_completo(caminho_entrada: str, caminho_saida: str) -> dict:
    """
    Pipeline de processamento com logging de cada etapa.
    Retorna dicionário com resultados intermediários.
    """
    resultados = {}
    
    # Carregar
    img = cv2.imread(caminho_entrada)
    if img is None:
        raise FileNotFoundError(f"Imagem não encontrada: {caminho_entrada}")
    resultados["original"] = img.copy()
    print(f"[1/4] Carregada: {img.shape}")
    
    # Pré-processar
    img_pre = preprocessar_imagem(img)
    resultados["preprocessada"] = img_pre.copy()
    print(f"[2/4] Pré-processada: {img_pre.shape}")
    
    # Melhorar contraste
    img_contraste = melhorar_contraste(img_pre)
    resultados["contraste"] = img_contraste.copy()
    print(f"[3/4] Contraste melhorado")
    
    # Detectar bordas
    img_bordas = detectar_bordas(img_contraste)
    resultados["bordas"] = img_bordas.copy()
    print(f"[4/4] Bordas detectadas")
    
    # Salvar resultado final
    cv2.imwrite(caminho_saida, img_bordas)
    print(f"✓ Salvo em: {caminho_saida}")
    
    return resultados

# --- Executar pipeline ---
if __name__ == "__main__":
    resultados = pipeline_completo(
        caminho_entrada="imagens/entrada/foto.jpg",
        caminho_saida="imagens/saida/resultado_pipeline.jpg"
    )
    
    # Acessar qualquer etapa intermediária
    cv2.imwrite("imagens/saida/etapa_contraste.jpg", resultados["contraste"])
```

---

## 7. Mini-Exercício: Pipeline Completo com Várias Transformações

Este exercício aplica várias transformações em uma mesma imagem e salva todas as etapas em um **grid comparativo**.

```python
"""
Mini-Exercício: Pipeline de Transformações
==========================================
Aplica 8 transformações diferentes em uma imagem e gera um mosaico comparativo.

Uso:
    python exercicio_transformacoes.py --imagem foto.jpg --saida saida/
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import argparse


def carregar_e_validar(caminho: str) -> np.ndarray:
    """Carrega imagem e valida que foi lida com sucesso."""
    img = cv2.imread(caminho)
    if img is None:
        raise FileNotFoundError(f"Imagem não encontrada: {caminho}")
    return img


def transformacoes_completas(img_bgr: np.ndarray) -> dict:
    """
    Aplica múltiplas transformações e retorna dicionário de resultados.
    Todas as imagens são convertidas para BGR para consistência.
    """
    h, w = img_bgr.shape[:2]
    resultado = {}

    # 1. Original (referência)
    resultado["1. Original"] = img_bgr.copy()

    # 2. Grayscale (de volta a BGR para o grid)
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    resultado["2. Grayscale"] = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # 3. Inversão de cores (negativo)
    resultado["3. Negativo"] = cv2.bitwise_not(img_bgr)

    # 4. Recorte da região central
    margem_y = h // 5
    margem_x = w // 5
    recorte = img_bgr[margem_y:h - margem_y, margem_x:w - margem_x]
    resultado["4. Recorte Central"] = cv2.resize(recorte, (w, h))  # Redimensiona para comparação

    # 5. Rotação 30° sem cortar
    M = cv2.getRotationMatrix2D((w // 2, h // 2), 30, 1.0)
    cos, sen = abs(M[0, 0]), abs(M[0, 1])
    nw, nh = int(h * sen + w * cos), int(h * cos + w * sen)
    M[0, 2] += nw / 2 - w // 2
    M[1, 2] += nh / 2 - h // 2
    rot = cv2.warpAffine(img_bgr, M, (nw, nh))
    resultado["5. Rotação 30°"] = cv2.resize(rot, (w, h))

    # 6. Segmentação de cor azul via HSV
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    mascara_azul = cv2.inRange(hsv, (100, 50, 50), (130, 255, 255))
    resultado["6. Filtro Azul (HSV)"] = cv2.bitwise_and(img_bgr, img_bgr, mask=mascara_azul)

    # 7. Equalização de histograma (CLAHE no canal V)
    hsv_eq = hsv.copy()
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    hsv_eq[:, :, 2] = clahe.apply(hsv_eq[:, :, 2])
    resultado["7. Equalização CLAHE"] = cv2.cvtColor(hsv_eq, cv2.COLOR_HSV2BGR)

    # 8. Detecção de bordas (Canny)
    bordas = cv2.Canny(gray, 50, 150)
    resultado["8. Bordas (Canny)"] = cv2.cvtColor(bordas, cv2.COLOR_GRAY2BGR)

    return resultado


def gerar_grid(transformacoes: dict, colunas: int = 4) -> np.ndarray:
    """
    Combina todas as imagens em um grid comparativo.
    Adiciona legenda em cada imagem.
    """
    nomes = list(transformacoes.keys())
    imagens = list(transformacoes.values())
    n = len(imagens)
    linhas = (n + colunas - 1) // colunas  # Arredonda para cima

    # Pega dimensões da primeira imagem como referência
    h, w = imagens[0].shape[:2]
    altura_legenda = 35

    # Cria canvas do grid
    canvas = np.zeros((linhas * (h + altura_legenda), colunas * w, 3), dtype=np.uint8)
    canvas[:] = (30, 30, 30)  # Fundo cinza escuro

    for idx, (nome, img) in enumerate(zip(nomes, imagens)):
        linha = idx // colunas
        col = idx % colunas

        # Posição no canvas
        y_ini = linha * (h + altura_legenda)
        x_ini = col * w

        # Redimensionar imagem se necessário
        img_resized = cv2.resize(img, (w, h))
        canvas[y_ini:y_ini + h, x_ini:x_ini + w] = img_resized

        # Adicionar legenda com fundo semi-transparente
        y_leg = y_ini + h
        canvas[y_leg:y_leg + altura_legenda, x_ini:x_ini + w] = (45, 45, 45)
        cv2.putText(
            canvas, nome,
            (x_ini + 8, y_leg + 23),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5, (220, 220, 220), 1, cv2.LINE_AA
        )

    return canvas


def main():
    parser = argparse.ArgumentParser(description="Pipeline de Transformações OpenCV")
    parser.add_argument("--imagem", default="foto.jpg", help="Caminho da imagem de entrada")
    parser.add_argument("--saida", default="saida/", help="Pasta de saída")
    args = parser.parse_args()

    pasta_saida = Path(args.saida)
    pasta_saida.mkdir(parents=True, exist_ok=True)

    print("=" * 50)
    print("  Pipeline de Transformações OpenCV")
    print("=" * 50)

    # Carregar imagem
    img = carregar_e_validar(args.imagem)
    print(f"\nImagem carregada: {args.imagem}")
    print(f"Dimensões: {img.shape[1]}×{img.shape[0]} px, {img.shape[2]} canais\n")

    # Aplicar transformações
    print("Aplicando transformações...")
    trans = transformacoes_completas(img)

    # Salvar cada transformação individualmente
    for nome, img_trans in trans.items():
        nome_arquivo = nome.split(". ")[1].lower().replace(" ", "_").replace("(", "").replace(")", "")
        caminho = pasta_saida / f"{nome_arquivo}.jpg"
        cv2.imwrite(str(caminho), img_trans)
        print(f"  ✓ Salvo: {caminho.name}")

    # Gerar e salvar grid comparativo
    print("\nGerando grid comparativo...")
    grid = gerar_grid(trans, colunas=4)
    caminho_grid = pasta_saida / "grid_completo.jpg"
    cv2.imwrite(str(caminho_grid), grid, [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(f"  ✓ Grid salvo: {caminho_grid}")
    print(f"     Dimensões do grid: {grid.shape[1]}×{grid.shape[0]} px")

    # Exibir no matplotlib
    grid_rgb = cv2.cvtColor(grid, cv2.COLOR_BGR2RGB)
    plt.figure(figsize=(20, 12))
    plt.imshow(grid_rgb)
    plt.title("Pipeline Completo — 8 Transformações", fontsize=16, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(str(pasta_saida / "grid_matplotlib.png"), dpi=150, bbox_inches="tight")
    plt.show()

    print("\n✅ Exercício concluído! Resultados em:", pasta_saida)


if __name__ == "__main__":
    main()
```

### Como Executar o Exercício

```bash
# Certifique-se de ter o ambiente virtual ativo
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

# Executar com imagem padrão
python exercicio_transformacoes.py

# Executar com imagem específica
python exercicio_transformacoes.py --imagem minha_foto.jpg --saida resultados/

# Resultado esperado:
# ==================================================
#   Pipeline de Transformações OpenCV
# ==================================================
# 
# Imagem carregada: minha_foto.jpg
# Dimensões: 1920×1080 px, 3 canais
# 
# Aplicando transformações...
#   ✓ Salvo: original.jpg
#   ✓ Salvo: grayscale.jpg
#   ✓ Salvo: negativo.jpg
#   ✓ Salvo: recorte_central.jpg
#   ✓ Salvo: rotação_30°.jpg
#   ✓ Salvo: filtro_azul_hsv.jpg
#   ✓ Salvo: equalização_clahe.jpg
#   ✓ Salvo: bordas_canny.jpg
# 
# Gerando grid comparativo...
#   ✓ Grid salvo: grid_completo.jpg
# 
# ✅ Exercício concluído!
```

---

## Referência Rápida: Conversões Mais Usadas

```python
import cv2

# Leitura e escrita
img = cv2.imread("imagem.jpg")
cv2.imwrite("saida.jpg", img)

# Conversões de cor
bgr_para_rgb  = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
bgr_para_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
bgr_para_hsv  = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
hsv_para_bgr  = cv2.cvtColor(img, cv2.COLOR_HSV2BGR)

# Transformações geométricas
redimensionado = cv2.resize(img, (largura, altura))
recortado      = img[y:y+h, x:x+w]
rotacionado    = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
espelhado      = cv2.flip(img, 1)   # 0=vertical, 1=horizontal, -1=ambos

# Histograma e equalização
hist  = cv2.calcHist([img], [0], None, [256], [0, 256])
eq    = cv2.equalizeHist(gray)
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
eq_adaptativa = clahe.apply(gray)

# Operações aritméticas (com saturação)
mais_brilho  = cv2.add(img, 50)
menos_brilho = cv2.subtract(img, 50)
```

---

*Documentação gerada para uso educacional — OpenCV 4.x com Python 3.10+*
