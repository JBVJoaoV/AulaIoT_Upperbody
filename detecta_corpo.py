import cv2
import serial
import time

# Carrega os classificadores Haar
fullbody_cascade = cv2.CascadeClassifier('haarcascade_fullbody.xml')
upperbody_cascade = cv2.CascadeClassifier('haarcascade_upperbody.xml')

# Inicia conexão com o Arduino
arduino = serial.Serial('COM8', 9600, timeout=1)
time.sleep(2)  # tempo para inicializar

# Captura da webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detecta corpos
    fullbodies = fullbody_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)
    upperbodies = upperbody_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)

    # Controle para envio
    if len(fullbodies) > 0:
        # Se encontrar corpo inteiro → envia C
        arduino.write(b"C")
        for (x, y, w, h) in fullbodies:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "Corpo Inteiro", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    elif len(upperbodies) > 0:
        # Se encontrar só corpo superior → envia B
        arduino.write(b"B")
        for (x, y, w, h) in upperbodies:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.putText(frame, "Corpo Superior", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
    else:
        # Se não detectar nada → envia A
        arduino.write(b"A")

    # Mostra na tela
    cv2.imshow('Detecção Corporal com Haar Cascade', frame)

    # Tecla 'q' para sair
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
