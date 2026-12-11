const int led1 = 13;  // LED 1 ở chân 13
const int led2 = 12;  // LED 2 ở chân 12

void setup() {
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    char cmd = Serial.read();

    switch (cmd) {
      case 'o':  // Bật LED1
        digitalWrite(led1, HIGH);
        Serial.println("o");
        break;

      case 'x':  // Tắt LED1
        digitalWrite(led1, LOW);
        Serial.println("x");
        break;

      case '1':  // Bật LED2
        digitalWrite(led2, HIGH);
        Serial.println("1");
        break;

      case '0':  // Tắt LED2
        digitalWrite(led2, LOW);
        Serial.println("0");
        break;
    }
  }
}
