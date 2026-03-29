#include <Arduino.h>

// ============ UART COMMUNICATION PINS ============
// UART0 (Built-in USB Serial)
// TX (ESP32 → Laptop): GPIO1
// RX (Laptop → ESP32): GPIO3
// Baud Rate: 115200
//
// ========== FTDI Connection (Alternative) ==========
// FTDI TX (Serial output) → GPIO3 (ESP32 RX)
// FTDI RX (Serial input)  → GPIO1 (ESP32 TX)
// FTDI GND               → ESP32 GND
// FTDI VCC (3.3V)        → ESP32 3.3V (or 5V if voltage regulator)
// ===================================================

// Pin definitions
#define LED1_PIN 12        // GPIO12 - LED 1
#define LED2_PIN 13        // GPIO13 - LED 2
#define PUSHBUTTON1_PIN 25 // GPIO25 - External Pushbutton 1
#define PUSHBUTTON2_PIN 26 // GPIO26 - External Pushbutton 2

// UART Pins (Used for Serial Communication)
// #define TX_PIN 1  // GPIO1  - UART TX (Data From ESP32 → FTDI/Laptop)
// #define RX_PIN 3  // GPIO3  - UART RX (Data From FTDI/Laptop → ESP32)
// Note: GPIO1 & GPIO3 are built-in UART0 pins, no need to configure explicitly

// LED State Variables
bool led1_state = false;
bool led2_state = false;

// Push Button States untuk debouncing
bool btn1_last_state = HIGH;
bool btn2_last_state = HIGH;
bool btn1_current_stable = HIGH;
bool btn2_current_stable = HIGH;
unsigned long btn1_last_debounce = 0;
unsigned long btn2_last_debounce = 0;
const unsigned long debounce_delay = 50;  // 50ms debounce

// Function prototypes (forward declarations)
void sendStatus();
void processCommand(String cmd);
void checkButtons();

void setup() {
    Serial.begin(115200);
    delay(2000);
    
    // Initialize LED pins as output
    pinMode(LED1_PIN, OUTPUT);
    pinMode(LED2_PIN, OUTPUT);
    
    // Initialize Button pins as input with pull-up
    pinMode(PUSHBUTTON1_PIN, INPUT_PULLUP);
    pinMode(PUSHBUTTON2_PIN, INPUT_PULLUP);
    
    // Turn OFF all LEDs initially
    digitalWrite(LED1_PIN, LOW);
    digitalWrite(LED2_PIN, LOW);
    
    Serial.println("\n================================");
    Serial.println("ESP32 LED Control - ON/OFF Mode");
    Serial.println("================================");
    Serial.println("\nUART Commands:");
    Serial.println("  LED1_ON   - Turn ON LED 1");
    Serial.println("  LED1_OFF  - Turn OFF LED 1");
    Serial.println("  LED2_ON   - Turn ON LED 2");
    Serial.println("  LED2_OFF  - Turn OFF LED 2");
    Serial.println("  ALL_ON    - Turn ON all LEDs");
    Serial.println("  ALL_OFF   - Turn OFF all LEDs");
    Serial.println("  STATUS    - Get LED status");
    Serial.println("================================\n");
    
    Serial.println("GPIO Pin Configuration:");
    Serial.println("  LED1:        GPIO12");
    Serial.println("  LED2:        GPIO13");
    Serial.println("  PUSHBUTTON1: GPIO25 (HIGH=released, LOW=pressed)");
    Serial.println("  PUSHBUTTON2: GPIO26 (HIGH=released, LOW=pressed)");
    Serial.println("========================================");
    Serial.println("Physical Pushbuttons Monitoring Active!\n");
    
    sendStatus();
}

void sendStatus() {
    Serial.print("STATUS:");
    Serial.print("LED1=");
    Serial.print(led1_state ? "1" : "0");
    Serial.print("|LED2=");
    Serial.print(led2_state ? "1" : "0");
    Serial.print("|PB1=");
    Serial.print(!digitalRead(PUSHBUTTON1_PIN) ? "1" : "0");
    Serial.print("|PB2=");
    Serial.println(!digitalRead(PUSHBUTTON2_PIN) ? "1" : "0");
}

void checkButtons() {
    // Check Button 1 (dengan debouncing)
    bool btn1_reading = digitalRead(PUSHBUTTON1_PIN);
    
    // Reset debounce timer jika state berubah
    if (btn1_reading != btn1_last_state) {
        btn1_last_debounce = millis();
    }
    
    // Cek apakah sudah stabil selama debounce_delay
    if ((millis() - btn1_last_debounce) > debounce_delay) {
        // State sudah stabil, cek apakah ada perubahan dari stable state
        if (btn1_reading != btn1_current_stable) {
            btn1_current_stable = btn1_reading;
            
            // Detect button press (transisi HIGH -> LOW)
            if (btn1_current_stable == LOW) {
                Serial.println("PUSHBUTTON 1 PRESS");
            }
        }
    }
    
    btn1_last_state = btn1_reading;
    
    // Check Button 2 (dengan debouncing)
    bool btn2_reading = digitalRead(PUSHBUTTON2_PIN);
    
    // Reset debounce timer jika state berubah
    if (btn2_reading != btn2_last_state) {
        btn2_last_debounce = millis();
    }
    
    // Cek apakah sudah stabil selama debounce_delay
    if ((millis() - btn2_last_debounce) > debounce_delay) {
        // State sudah stabil, cek apakah ada perubahan dari stable state
        if (btn2_reading != btn2_current_stable) {
            btn2_current_stable = btn2_reading;
            
            // Detect button press (transisi HIGH -> LOW)
            if (btn2_current_stable == LOW) {
                Serial.println("PUSHBUTTON 2 PRESS");
            }
        }
    }
    
    btn2_last_state = btn2_reading;
}

void processCommand(String cmd) {
    cmd.toUpperCase();
    cmd.trim();
    
    if (cmd == "LED1_ON") {
        digitalWrite(LED1_PIN, HIGH);
        led1_state = true;
        Serial.println("LED1: ON");
    }
    else if (cmd == "LED1_OFF") {
        digitalWrite(LED1_PIN, LOW);
        led1_state = false;
        Serial.println("LED1: OFF");
    }
    else if (cmd == "LED2_ON") {
        digitalWrite(LED2_PIN, HIGH);
        led2_state = true;
        Serial.println("LED2: ON");
    }
    else if (cmd == "LED2_OFF") {
        digitalWrite(LED2_PIN, LOW);
        led2_state = false;
        Serial.println("LED2: OFF");
    }
    else if (cmd == "ALL_ON") {
        digitalWrite(LED1_PIN, HIGH);
        digitalWrite(LED2_PIN, HIGH);
        led1_state = true;
        led2_state = true;
        Serial.println("ALL LEDs: ON");
    }
    else if (cmd == "ALL_OFF") {
        digitalWrite(LED1_PIN, LOW);
        digitalWrite(LED2_PIN, LOW);
        led1_state = false;
        led2_state = false;
        Serial.println("ALL LEDs: OFF");
    }
    else if (cmd == "STATUS") {
        sendStatus();
    }
    else if (cmd.length() > 0) {
        Serial.print("Unknown command: ");
        Serial.println(cmd);
    }
}

void loop() {
    // Check physical buttons (highest priority for responsiveness)
    checkButtons();
    
    // Check UART commands from GUI or terminal
    if (Serial.available()) {
        String cmd = Serial.readStringUntil('\n');
        processCommand(cmd);
    }
}
