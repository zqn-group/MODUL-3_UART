# ESP32 LED Control dengan Pushbutton - Wiring Diagram

## ⚠️ PENTING: Voltage Level ESP32

**ESP32 menggunakan logika 3.3V**, BUKAN 5V!
- GPIO Input: 0V (LOW) hingga 3.3V (HIGH)
- GPIO Output: 0V atau 3.3V
- **Pull-up Internal: +3.3V**

---

## 📌 Pin Configuration

| Component | GPIO | Voltage | Notes |
|-----------|------|---------|-------|
| **LED 1** | GPIO 12 | 3.3V | Sink mode (HIGH = ON) |
| **LED 2** | GPIO 13 | 3.3V | Sink mode (HIGH = ON) |
| **Pushbutton 1** | GPIO 25 | 3.3V | INPUT_PULLUP, Active LOW |
| **Pushbutton 2** | GPIO 26 | 3.3V | INPUT_PULLUP, Active LOW |
| **UART TX** | GPIO 1 | 3.3V | Serial output ke Laptop |
| **UART RX** | GPIO 3 | 3.3V | Serial input dari Laptop |
| **GND** | GND | 0V | Ground reference |
| **VCC** | 3.3V/5V | - | Power supply |

---

## 🔌 LED Wiring (2 opsi)

### Opsi 1: LED Standar (Recommended)
```
GPIO 12/13 ──[220Ω resistor]── LED (+) ──┐
                                          │
                                         GND
                                       
Resistor: 1/4W, 220Ω (untuk arus ≈15mA)
```

**Circuit Explanation:**
- Ketika GPIO HIGH (3.3V): LED nyala
- Ketika GPIO LOW (0V): LED mati
- Resistor membatasi arus: I = (3.3V - 1.8V) / 220Ω ≈ 6.8mA

### Opsi 2: LED dengan Resistor pada Anoda (Alternative)
```
3.3V ──[220Ω resistor]── LED (+) ──┐
                                    │
                            GPIO 12/13
                                    │
                                   GND
```

---

## 🔘 Pushbutton Wiring (dengan INPUT_PULLUP)

```
                    3.3V (Internal Pull-up)
                       ▲
                       │
                       R (internal ~10kΩ)
                       │
GPIO 25/26 ◄──────────┼─────────[Button Switch]─────► GND
          Input       │
                      │
                    (when pressed = 0V)
```

**Voltage Levels:**
- **Button NOT Pressed** → GPIO = HIGH (3.3V via internal pull-up)
- **Button PRESSED** → GPIO = LOW (0V via ground connection)

**Pengecekan:** ✅ **BENAR 3.3V** - INPUT_PULLUP secara otomatis pull ke VCC (3.3V)

---

## 📐 Full Connection Diagram

```
                        ┌─────────────────────┐
                        │      ESP32 Dev      │
                        │    Board (40pin)    │
                        │                     │
    ┌───────────────────┼─────────────────────┼───────────────────┐
    │                   │                     │                   │
    │                   │   POWER SECTION:    │                   │
    │              ┌────┤ VCC → 3.3V OUT     │                  │
    │              │    │ GND (x2) → GND ←──┤──────┐            │
    │              │    │                     │      │            │
    │              │    │   GPIO PINS:        │      │            │
    │              │    │ GPIO 12 → LED 1    │      │            │
    │              │    │ GPIO 13 → LED 2    │      │            │
    │              │    │ GPIO 25 → BTN 1    │      │            │
    │              │    │ GPIO 26 → BTN 2    │      │            │
    │              │    │ GPIO 1  → TX (UART)│      │            │
    │              │    │ GPIO 3  → RX (UART)│      │            │
    │              └────┤                     │      │            │
    │                   └─────────────────────┘      │            │
    │                                                │            │
    │           LED1 Circuit                         │            │
    │           ─────────────────                    │            │
    │     GPIO12 ──[220Ω]──├────────────┐            │            │
    │                       │            │            │            │
    │                      (┤)           │            │            │
    │                      _│_           │            │            │
    │                       │            │            │            │
    │                      GND ◄─────────┴────────────┼────────────┘
    │                                    │            │
    │           LED2 Circuit             │            │
    │           ─────────────────        │            │
    │     GPIO13 ──[220Ω]──├────────────┤            │
    │                       │            │            │
    │                      (┤)           │            │
    │                      _│_           │            │
    │                       │            │            │
    │                      GND ◄─────────┘            │
    │                                                 │
    │           Pushbutton Circuits                   │
    │           ─────────────────────                 │
    │     GPIO25 ◄──[SW1]─────► GND ◄────────────────┘
    │     (pull-up internal)
    │
    │     GPIO26 ◄──[SW2]─────► GND ◄────────────────┘
    │     (pull-up internal)
    │
    │ Note: SW1 & SW2 = Tactile pushbuttons
    │       (Active LOW when pressed)

```

---

## ✅ Komponen yang Diperlukan

1. **ESP32 Dev Board** (1x)
   - Built-in USB atau FTDI module alternative
   - Supply power: USB atau external 5V

2. **LED** (2x)
   - Type: 5mm atau 3mm standard LED
   - Color: Sesuai preferensi
   - Voltage rating: 2V (untuk RED/YELLOW/GREEN)

3. **Resistor** (2x)
   - Value: 220Ω, 1/4W
   - Purpose: Current limiting untuk LED
   - Aman untuk 6-8mA arus

4. **Pushbutton** (2x)
   - Type: Tactile pushbutton switch
   - Rating: Minimal 3.3V, 50mA (standar)
   - Jenis: Normally Open (NO)

5. **Wire/Kabel** 
   - Jumper wire atau solid wire 22-24 AWG
   - Color coded untuk kemudahan

6. **Breadboard** (optional tapi recommended)
   - Untuk prototipe testing

---

## 🔍 Verifikasi Pushbutton 3.3V

### ✅ BENAR - Pushbutton 3.3V?

**YA, BENAR!** Alasannya:

1. **INPUT_PULLUP Internal**
   ```cpp
   pinMode(PUSHBUTTON1_PIN, INPUT_PULLUP);  // Otomatis pull ke 3.3V
   ```
   - ESP32 punya resistor pull-up internal (~10-15kΩ)
   - Ketika tidak ada input, default HIGH = 3.3V

2. **Pushbutton Koneksi**
   - Switch hanya shorting ke GND (0V)
   - Tidak perlu power khusus
   - Cocok untuk 3.3V logic level

3. **Voltage Logic**
   ```
   Button NOT pressed:  GPIO = HIGH (3.3V)  ← dari internal pull-up
   Button PRESSED:      GPIO = LOW (0V)     ← shorting ke GND
   ```

4. **Safety**
   - GPIO 25, 26 mendukung 3.3V input
   - Arus maksimal: ~40mA per pin (aman untuk pushbutton)
   - Tidak ada risiko voltage drop

---

## ⚡ Power Calculation

### LED Arus Consumption
```
Arus per LED = (Vgpio - Vled) / R
            = (3.3V - 2.0V) / 220Ω
            = 1.3V / 220Ω
            ≈ 5.9mA per LED

Total untuk 2 LED = ~12mA
Maximum GPIO: 40mA → AMAN ✅
```

### Pushbutton Arus Consumption
```
Pull-up Arus = Vcc / R_internal
            = 3.3V / 10kΩ
            ≈ 0.33mA when pressed

SANGAT KECIL → AMAN ✅
```

---

## 📝 Testing Checklist

- [ ] LED 1 menyala ketika GPIO12 HIGH via GUI
- [ ] LED 2 menyala ketika GPIO13 HIGH via GUI
- [ ] Pushbutton 1 (GPIO25) mendeteksi press → toggle LED 1
- [ ] Pushbutton 2 (GPIO26) mendeteksi press → toggle LED 2
- [ ] UART communicate @ 115200 bps
- [ ] Console display "PUSHBUTTON X PRESS"
- [ ] All LEDs OFF when power-on
- [ ] STATUS command works correctly

---

## 🎯 Kesimpulan: Voltage Level

| Aspek | Status | Catatan |
|-------|--------|---------|
| **GPIO Voltage** | ✅ 3.3V | Spec ESP32 |
| **LED Voltage** | ✅ 3.3V | Dengan resistor 220Ω |
| **Pushbutton Input** | ✅ 3.3V | Via internal pull-up |
| **Pushbutton Safety** | ✅ AMAN | No external power needed |
| **Overall Compatibility** | ✅ OK | Semua component compatible |

**Kesimpulan: WIRING SUDAH BENAR! ✅**

