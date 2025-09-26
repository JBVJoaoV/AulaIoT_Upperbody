#define LedR 11
#define LedY 10 
#define LedG 9

void setup() {
  // Inicia a comunicação serial a 9600 bps
  Serial.begin(9600); 
  // Configura o pino do LED como saída
  pinMode(LedR, OUTPUT);
  pinMode(LedY, OUTPUT);
  pinMode(LedG, OUTPUT);
}

void loop() {
  // Verifica se há dados disponíveis para ler na serial
  if (Serial.available() > 0) {
    // Lê o dado recebidocv
    char comando = Serial.read();

    // Se o comando for 'A', acende o LED Vermelho
    if (comando == 'A' || comando == 'a') {
      digitalWrite(LedR, HIGH);
      digitalWrite(LedY, LOW);
      digitalWrite(LedG, LOW);
    } 
    // Se o comando for 'D', acende o LED Amarelo
    else if (comando == 'B' || comando == 'b') {
      digitalWrite(LedY, HIGH);
      digitalWrite(LedR, LOW);
      digitalWrite(LedG, LOW);
    }
    // Se o comando for 'X', acende o LED Verde
    else if (comando == 'C' || comando == 'c'){
      digitalWrite(LedG, HIGH);
      digitalWrite(LedR, LOW);
      digitalWrite(LedY, LOW);
    }

  }
}
