# Visual Wiring Diagram untuk ESP32 LED Control

## Diagram Skematik (ASCII Art Alternative)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                          ESP32 WIRING SCHEMATIC                              │
└──────────────────────────────────────────────────────────────────────────────┘

                              ESP32 Dev Board
                         ┌─────────────────────┐
                         │  POWER & GND PIN:   │
                    ┌────┤  3.3V ─────────┬─┐  │
                    │    │  GND ──────────┼─┤  │
                    │    │                │ │  │
                    │    │  GPIO PINS:    │ │  │
                    │    │  GPIO12 ───────┼─┤  │ (LED 1)
                    │    │  GPIO13 ───────┼─┤  │ (LED 2)
                    │    │  GPIO25 ───────┼─┤  │ (Pushbutton 1)
                    │    │  GPIO26 ───────┼─┤  │ (Pushbutton 2)
                    │    │  GPIO1 ────────┼─┤  │ (TX UART)
                    │    │  GPIO3 ────────┼─┤  │ (RX UART)
                    │    └────┬───────────┼─┘  │
                    │         │           │    │
                    └─────────┼───────────┘    │
                              │                │
        ┌─────────────────────┘                │
        │                                      │
        │      ┌──────────────────────────────┘
        │      │
        │      ├─────────────────────────────────────────┐
        │      │                                         │
        ▼      ▼                                         ▼
    ┌────────────┐                              ┌────────────────┐
    │ LED 1      │                              │ LED 2          │
    │ Circuit    │                              │ Circuit        │
    │            │                              │                │
    │ GPIO12 ───[220Ω]─┬─LED(+)               │ GPIO13 ───[220Ω]─┬─LED(+)
    │              │   │                       │              │   │
    │              │  LED(-)=Cathode           │              │  LED(-)=Cathode
    │              │   │                       │              │   │
    │              │   ▼                       │              │   ▼
    │              └──GND ◄────────┐           │              └──GND ◄────────┐
    │                 (0V)         │           │                 (0V)         │
    │                              │           │                              │
    └──────────────────────────────┼───────────┴──────────────────────────────┘
                                   │
                                   │
        ┌──────────────────────────┘
        │
        │   PUSHBUTTON CIRCUITS
        │
        ├─────────────────────────────────────────────────────────────────┐
        │                                                                 │
        │   GPIO25 (INPUT_PULLUP)                                        │
        │       ▲                                                        │
        │       │                                                        │
        │   ┌───┴────────────────────────────────┐                       │
        │   │   Internal Pull-up (~10-15kΩ)     │                       │
        │   │   pulls to 3.3V when no input     │                       │
        │   │                                   │                       │
        │   ├────[Pushbutton SW1]────► GND      │                       │
        │   │                          (0V)      │                       │
        │   │   State:                          │                       │
        │   │   • No press  → GPIO = HIGH (3.3V)│                       │
        │   │   • Pressed   → GPIO = LOW  (0V)  │                       │
        │   └───────────────────────────────────┘                       │
        │                                                                │
        │   GPIO26 (INPUT_PULLUP)                                        │
        │       ▲                                                        │
        │       │                                                        │
        │   ┌───┴────────────────────────────────┐                       │
        │   │   Internal Pull-up (~10-15kΩ)     │                       │
        │   │   pulls to 3.3V when no input     │                       │
        │   │                                   │                       │
        │   ├────[Pushbutton SW2]────► GND      │                       │
        │   │                          (0V)      │                       │
        │   │   State:                          │                       │
        │   │   • No press  → GPIO = HIGH (3.3V)│                       │
        │   │   • Pressed   → GPIO = LOW  (0V)  │                       │
        │   └───────────────────────────────────┘                       │
        │                                                                │
        └────────────────────────────────────────────────────────────────┘
                                   │
                                   ▼
                                  GND
                           (Common Ground Reference)


VOLTAGE LEVELS:
══════════════
3.3V (GPIO High)    ─────────────────────┬──────────── (Internal Pull-up)
                                         │ R_internal
                                         │ ~10-15kΩ
                                         │
GPIO Input (HIgh state when not pressed) ┤
                                         │ [Pushbutton]
                                         │
0V (GPIO Low)       ─────────────────────┴──────────── (When button pressed)
                                                           (Ground)

```

---

## 📊 Voltage State Truth Table

| Event | GPIO State | Voltage | LED State | Program Sees |
|-------|-----------|---------|-----------|--------------|
| **Button NOT pressed** | HIGH | 3.3V | OFF | digitalRead() = HIGH (1) |
| **Button PRESSED** | LOW | 0V | LED Toggles ON | digitalRead() = LOW (0) |
| **Commands ON** | HIGH | 3.3V | ON | GPIO drives HIGH |
| **Commands OFF** | LOW | 0V | OFF | GPIO drives LOW |

---

## 🔧 Pin Mapping Quick Reference

```cpp
// Dalam file main.cpp
#define LED1_PIN 12         // GPIO 12 → LED 1 ✓
#define LED2_PIN 13         // GPIO 13 → LED 2 ✓
#define PUSHBUTTON1_PIN 25  // GPIO 25 → BTN 1 (3.3V INPUT_PULLUP) ✓
#define PUSHBUTTON2_PIN 26  // GPIO 26 → BTN 2 (3.3V INPUT_PULLUP) ✓

Serial.begin(115200);  // UART @ 115200 bps ✓
// TX: GPIO 1 (built-in)
// RX: GPIO 3 (built-in)
```

---

## ⚡ Safety & Current Analysis

### Per-Pin Usage:
```
GPIO 12 (LED1):     ~6mA output current   │ Safe ✅
GPIO 13 (LED2):     ~6mA output current   │ Safe ✅
GPIO 25 (BTN1):     ~0.33mA pull-up      │ Safe ✅
GPIO 26 (BTN2):     ~0.33mA pull-up      │ Safe ✅
────────────────────────────────────────────
Total: ~12.66mA                          │ Well under ESP32 budget
```

### ESP32 Capabilities:
```
Maximum per GPIO:   40mA
Maximum all GPIOs:  >200mA (more than enough for this project)
```

**Kesimpulan: AMAN! ✅**

---

## 🎯 Implementation Tips

### 1️⃣ **Untuk Testing Awal (Breadboard)**
```
- Gunakan breadboard
- Jumper wire dari GPIO ke LED+resistor
- Jumper wire dari LED- ke GND
- Pushbutton langsung tancap ke breadboard
- Pastikan GND semua terhubung ke ESP32 GND
```

### 2️⃣ **Resistor Warna Code (220Ω)**
```
Red    - Brown    - Brown    - Gold
2      - 2        - 0        - ±5%
─────────────────────────────────
220 Ohm
```

### 3️⃣ **LED Polarity**
```
      ╱ (Flat side = Cathode/-)
     ╱
    ╱_╱
     │
Short leg = Cathode (-)   → Connect to GND
Long leg  = Anode (+)     → Connect to resistor

Cara check: Longer leg is POSITIVE (+)
```

### 4️⃣ **Pushbutton Koneksi**
```
Pushbutton = Normally Open (NO) switch
- Dua kaki diagonal terhubung saat ditekan
- Sisi lain berlawanan, tidak terhubung
- Untuk INPUT_PULLUP: Satu kaki ke GPIO, satunya ke GND
```

---

## ✨ Final Verification Checklist

- [ ] **Voltage Check**: Semua menggunakan 3.3V ✓
- [ ] **GPIO Pins**: 12, 13, 25, 26 sesuai config ✓
- [ ] **LED Resistor**: 220Ω untuk current limiting ✓
- [ ] **Pushbutton Pull-up**: INPUT_PULLUP internal di semua pin ✓
- [ ] **Ground Connection**: Semua GND terhubung ke ESP32 GND ✓
- [ ] **No Voltage Mismatch**: Tidak ada 5V ke ESP32 ✓
- [ ] **Current Safe**: Setiap pin < 40mA ✓

---

## 📞 Troubleshooting Common Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| LED tidak menyala | Resistor terlalu besar | Gunakan 220Ω bukan 1kΩ |
| LED redup | Resistor terlalu besar | Turunkan ke 220-330Ω |
| Pushbutton tidak detect | GND tidak connected | Pastikan GND terhubung |
| Pushbutton always LOW | Hardware bouncing | Debouncing sudah di code |
| LED terbakar | Salah pasang polarity | Check: long leg = +, short leg = - |
| Unstable reading | Wire lepas/longgar | Ketat-ketat semua koneksi |

---

**KESIMPULAN AKHIR: Wiring sudah BENAR dan AMAN! ✅**

Pushbutton dengan INPUT_PULLUP otomatis menggunakan 3.3V dari internal pull-up resistor. Tidak perlu supply eksternal. Semua komponen compatible dengan ESP32 3.3V logic level.

