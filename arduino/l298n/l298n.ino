#include<Wire.h>
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27,44,4);

//cac chan motor 1 
const int enA = 6; // (V5) chân 6 - ENA (L298N)
const int in1 = 7; // (V5) chân 7 - IN1 (L298N)
const int in2 = 5; // (V5) chân 5 - IN2 (L298N)
const int in3 = 4; // (V5) chân 4 - IN3 (L298N)
const int in4 = 2; // (V5) chân 2 - IN4 (L298N)
const int enB = 3; // (V5) chân 3 - ENB (L298N)
 


int tocdo;
int i;

void setup() {
pinMode (enA, OUTPUT);
pinMode (in1 , OUTPUT);
pinMode (in2 , OUTPUT);
pinMode (in3 , OUTPUT);
pinMode (in4 , OUTPUT);
pinMode (enB , OUTPUT);

lcd.init();
lcd.backlight();
lcd.setCursor(0,0);
lcd.print("  HELLO  ");
delay(1000);

}


void loop() {
  for(i=0;i<=255;i++)
  {
  set_speed(i,i);
  tien();
  delay(100);
  }
  for(i=255;i>=0;i--)
  {
  set_speed(i,i);
  tien();
  delay(100);
  }
}

void set_speed(int tocdo1,int tocdo2)
{
analogWrite(enA,tocdo1);
analogWrite(enB,tocdo2);
tocdo = tocdo1*100/255;
lcd.setCursor(0,1);
lcd.print("TOC DO :");
lcd.setCursor(10,1);
lcd.print(tocdo);
lcd.setCursor(12,1);
lcd.print("%");
}

void tien()
{
digitalWrite(in1,HIGH);
digitalWrite(in2,LOW);
digitalWrite(in3,HIGH);
digitalWrite(in4,LOW);
show_state(1);

}

void show_state(int di)
{ 
  lcd.setCursor(0, 0);
  lcd.print("State:"); 
  switch(di)
  {
    case 1: lcd.print(" Tien ");
    break;
    case 2: lcd.print(" Lui ");
    break;
    case 3: lcd.print(" phai");
    break;
    case 4: lcd.print(" trai "); 
    break;
    case 5: lcd.print(" Dung "); 
    break;
    default: break; 
  }
} 


