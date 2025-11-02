
// === Arduino Joystick Bluetooth Controller ===
// Hardware:
//  - Arduino UNO
//  - HC-05 Bluetooth Module (TX→RX, RX→TX, 5V, GND)
//  - Joystick (VRx→A0, VRy→A1, SW→pin 7)

int VRx = A0;
int VRy = A1;
int SW = 7;

void setup() {
  Serial.begin(9600);     // Bluetooth default baud rate
  pinMode(SW, INPUT_PULLUP);
}

void loop() {
  int xValue = analogRead(VRx);   // Read X-axis
  int yValue = analogRead(VRy);   // Read Y-axis
  int button = digitalRead(SW);   // Read button press (LOW = pressed)

  // Map values to -100 to 100 range
  int mappedX = map(xValue, 0, 1023, -100, 100);
  int mappedY = map(yValue, 0, 1023, -100, 100);

  // Send data via Bluetooth as "X:Y:Button\n"
  Serial.print(mappedX);
  Serial.print(":");
  Serial.print(mappedY);
  Serial.print(":");
  Serial.println(button);

  delay(100); // Send data every 0.1s
}
