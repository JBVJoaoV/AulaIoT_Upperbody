# Detecção de Corpo com OpenCV + Arduino

Este projeto utiliza **Python + OpenCV** para detectar pessoas através de classificadores Haar Cascade, diferenciando entre **corpo superior** e **corpo inteiro**, e envia sinais para um **Arduino** via porta serial.

## 🚀 Funcionalidades
- Detecta **corpo inteiro** em tempo real via webcam.
- Detecta **corpo superior** em tempo real via webcam.
- Envia comandos para o Arduino conforme a detecção:
  - `A` → Nenhum corpo detectado.
  - `B` → Corpo superior detectado.
  - `C` → Corpo inteiro detectado.

## 🛠️ Tecnologias Utilizadas
- [Python 3](https://www.python.org/)
- [OpenCV](https://opencv.org/)
- [PySerial](https://pyserial.readthedocs.io/en/latest/)
- Arduino (comunicação via porta serial)

## 📂 Estrutura do Projeto
```
📁 projeto-deteccao
 ┣ 📁 codigoLed
   ┗ 📜 codigoLed.ino
 ┣ 📜 detecta_corpo.py                
 ┣ 📜 haarcascade_fullbody.xml
 ┣ 📜 haarcascade_upperbody.xml
 ┗ 📜 README.md              
```

## ⚙️ Instalação e Uso

1. **Clone o repositório** ou copie os arquivos para o seu computador.

2. **Instale as dependências** no repositório raiz do projeto:
   ```bash
   pip install opencv-python pyserial
   ```

3. **Conecte o Arduino** na porta USB e ajuste a porta no código:
   ```python
   arduino = serial.Serial('COM8', 9600, timeout=1)
   ```
   > No Linux ou Mac, pode ser algo como `/dev/ttyUSB0`.

4. **Execute o programa**:
   ```bash
   python detecta_corpo.py
   ```

5. **Controles**:
   - A janela da webcam abrirá mostrando as detecções.
   - Pressione `q` para encerrar.

## 🔌 Comunicação com o Arduino
- O Arduino deve estar programado para **ler da porta serial** e reagir conforme os caracteres recebidos:
  - `A` → Nenhum corpo detectado.
  - `B` → Corpo superior detectado.
  - `C` → Corpo inteiro detectado.



## 📌 Observações
- Os arquivos `haarcascade_fullbody.xml` e `haarcascade_upperbody.xml` devem estar na **mesma pasta do código**.
- A detecção pode variar conforme **iluminação** e **posição da câmera**.
- Recomendado usar câmera em posição **frontal** para melhores resultados.

---

💡 **Ideia de melhorias futuras**:
- Usar **MediaPipe** para maior precisão.
- Enviar também o número de pessoas detectadas.
- Integrar com outros sensores no Arduino.

---
👨‍💻 Desenvolvido com Python, OpenCV e Arduino.
