#include <LiquidCrystal.h>
LiquidCrystal lcd(12, 11, 5, 4, 3, 2); 
#define greenLed 6
#define redLed 7
#define MQ2_DigitalPin 8
unsigned long elapsedTime; 
bool state, preState; 
void setup() {
 lcd.begin(16, 2); 
 Serial.begin(9600); 
 pinMode(MQ2_DigitalPin, INPUT); 
 pinMode(greenLed, OUTPUT); 
 pinMode(redLed, OUTPUT); 
}

void loop() {
  if (millis() - elapsedTime >= 100) {
    state = digitalRead(MQ2_DigitalPin); 
    if (state != preState) {
      lcd.setCursor(0, 0); 
      lcd.print("                "); // Xóa dòng
    }

    lcd.setCursor(0, 0); 
    if (state) {
      lcd.print("Gas detected"); 
      digitalWrite(greenLed, LOW); 
      digitalWrite(redLed, HIGH); 
      Serial.println("1");  // <-- Gửi trạng thái đến Python
    } else {
      lcd.print("Gas no detected"); 
      digitalWrite(greenLed, HIGH); 
      digitalWrite(redLed, LOW); 
      Serial.println("0");  // <-- Gửi trạng thái đến Python
    }

    elapsedTime = millis(); 
    preState = state; 
  }
}