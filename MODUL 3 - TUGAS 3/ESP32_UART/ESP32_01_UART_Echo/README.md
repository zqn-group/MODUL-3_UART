# ESP32 LED Control dengan Toggle & Physical Pushbuttons

## 📋 Daftar File Dokumentasi
- **README.md** (file ini) - Overview & setup
- **WIRING.md** - Detailed wiring specifications
- **WIRING_DIAGRAM.md** - Visual diagrams & schematics

---

## 🎯 Project Overview

Sistem kontrol LED ESP32 berbasis UART dengan fitur:
- ✅ Kontrol 2 LED via GUI (ON/OFF/TOGGLE)
- ✅ Physical pushbuttons untuk control langsung
- ✅ Real-time monitoring status LED
- ✅ Automatic LED toggle saat pushbutton ditekan
- ✅ Toggle mode untuk kontrol mudah
- ✅ Robust button debouncing (50ms)

---

## 🔧 Hardware Requirements

### Komponen Elektronik:
1. **ESP32 Dev Board** (1x)
   - Voltage: 3.3V logic level
   - Supply: USB atau 5V eksternal

2. **LED** (2x) 
   - Type: Standard 5mm LED
   - Rating: 2V forward voltage
   - Current: 5-20mA typical

3. **Resistor** (2x)
   - Value: 220Ω, 1/4W
   - Purpose: Current limiting untuk LED

4. **Pushbutton/Switch** (2x)
   - Type: Tactile pushbutton (normally open)
   - Rating: 3.3V, 50mA minimum
   - NO external power needed (menggunakan internal pull-up)

5. **Kabel & Breadboard**
   - Jumper wires untuk koneksi
   - (Optional) Breadboard untuk prototipe

---

## 📍 GPIO Pin Configuration

```
ESP32 GPIO PIN MAPPING:
═══════════════════════════════════════════════════════════
Component      │ GPIO │ Voltage │ Mode              │ Status
───────────────┼──────┼─────────┼──────────────────┼─────────
LED 1          │ 12   │ 3.3V    │ OUTPUT           │ ✅
LED 2          │ 13   │ 3.3V    │ OUTPUT           │ ✅
Pushbutton 1   │ 25   │ 3.3V    │ INPUT_PULLUP     │ ✅
Pushbutton 2   │ 26   │ 3.3V    │ INPUT_PULLUP     │ ✅
UART TX        │ 1    │ 3.3V    │ AUTO (UART HW)   │ ✅
UART RX        │ 3    │ 3.3V    │ AUTO (UART HW)   │ ✅
GND            │ GND  │ 0V      │ Ground Reference │ ✅
```

---

## 🔌 Wiring Diagram (Quick Reference)

### LED 1 & LED 2 Circuit:
```
GPIO 12/13 ──[220Ω]──(+)LED──┐
                               │
                              GND (0V)
```

### Pushbutton 1 & 2 Circuit:
```
GPIO 25/26 ◄─── [Pushbutton] ───► GND
           ▲                       
           │ Internal Pull-up (3.3V)
           │ ~10-15kΩ

STATE:
- Button NOT pressed  → GPIO = HIGH (3.3V)
- Button PRESSED      → GPIO = LOW (0V)
```

**✅ VERIFIKASI PUSHBUTTON 3.3V:**
- Input pull-up menggunakan 3.3V internal resistor
- Tidak ada external power needed
- Voltage level: 3.3V (aman untuk ESP32)
- **BENAR & AMAN!** ✅

Lihat `WIRING_DIAGRAM.md` untuk detail lengkap dan ASCII schematics.

---

## 💻 Software Setup

### 1. ESP32 Firmware
```bash
# Build
cd practicuum/ESP32/ESP32_01_UART_Echo
platformio run

# Upload
platformio run --target upload
```

### 2. Python GUI
```bash
# Syarat: Python 3.7+, PyQt5, pySerial
cd GUI
pip install PyQt5 pyserial
python main.py
```

---

## 📝 Commands (UART Protocol)

### GUI & UART Command Set:
```
LED CONTROL:
├─ LED1_ON      → Nyalakan LED 1
├─ LED1_OFF     → Matikan LED 1
├─ LED2_ON      → Nyalakan LED 2
├─ LED2_OFF     → Matikan LED 2
├─ ALL_ON       → Nyalakan semua LED
├─ ALL_OFF      → Matikan semua LED
├─ TOGGLE1      → Toggle LED 1 (ON→OFF / OFF→ON)
├─ TOGGLE2      → Toggle LED 2 (ON→OFF / OFF→ON)
└─ STATUS       → Get current LED status

STATUS Response Format:
└─ STATUS:LED1=X|LED2=X|PB1=X|PB2=X
   Dimana: X = 0 (OFF/not pressed) atau 1 (ON/pressed)

PHYSICAL BUTTON:
└─ Menekan pushbutton GPIO25/26 → AUTO TOGGLE LED
   + Output: "PUSHBUTTON X PRESS"
```

---

## 🎮 GUI Features

### Control Section:
- **ON/OFF/TOGGLE buttons** untuk setiap LED
- **All LEDs ON/OFF** - untuk kontrol simultan
- **Get Status** - untuk query status terkini

### Monitoring Section:
- **LED Status Display** - Real-time LED state dengan warna
- **Pushbutton Monitor** - Menampilkan "PRESSED" saat tombol ditekan
- **Console/Log** - Debug & event monitoring

### Connection:
- **COM Port Auto-detect** dengan manual selection
- **Baud Rate**: Configurable (default 115200)
- **Connect/Disconnect** buttons

---

## 🔍 Testing Instructions

### 1. Build & Upload:
```bash
cd ESP32_01_UART_Echo
platformio run --target upload
```

### 2. Jalankan GUI:
```bash
cd GUI
python main.py
```

### 3. Connect ke ESP32:
- Pilih COM port (biasanya COM3-COM20)
- Klik "Connect"
- Tunggu 2 detik (ESP32 initialization)

### 4. Test Fitur:

#### Test ON/OFF:
```
1. Klik "ON" pada LED 1
   → Harusnya: LED 1 menyala, console: "LED1: ON"

2. Klik "OFF" pada LED 1
   → Harusnya: LED 1 mati, console: "LED1: OFF"
```

#### Test TOGGLE:
```
1. Klik "TOGGLE" pada LED 1
   → If OFF → Turns ON
   → If ON  → Turns OFF
   
2. Repeat untuk LED 2
```

#### Test Physical Pushbutton:
```
1. Tekan pushbutton GPIO25
   → Konsol: "PUSHBUTTON 1 PRESS"
   → LED 1 toggle otomatis

2. Tekan pushbutton GPIO26
   → Konsol: "PUSHBUTTON 2 PRESS"
   → LED 2 toggle otomatis
```

#### Test ALL Commands:
```
1. "All LEDs ON"   → Semua LED menyala
2. "All LEDs OFF"  → Semua LED mati
3. "Get Status"    → Lihat STATUS response
```

---

## ⚡ Voltage & Safety Specifications

### Logic Levels:
```
ESP32 GPIO: 3.3V logic
├─ HIGH: 3.3V (2.2V - 3.6V typical)
├─ LOW:  0V   (0V - 1.0V typical)
└─ Safe for all pins (no 5V tolerance!)
```

### Current Limits (Safe):
```
Per GPIO:   40mA max
- LED draw: ~6mA each
- Pull-up:  ~0.33mA each
- Total:    ~12.66mA << 40mA ✅ SAFE

Power supply:
- USB: ~500mA available
- External 5V: Minimal 300mA recommended
```

### Component Ratings:
```
LED:       2-20mA typical (our setup: ~6mA) ✅
Resistor:  1/4W (0.25W) sufficient ✅
Pushbutton: 3.3V rated ✅
All GPIO:  3.3V logic level ✅
```

---

## 🐛 Troubleshooting

### Issue: GUI tidak bisa connect ke ESP32
**Solution:**
1. Check COM port di Device Manager
2. Install USB driver untuk ESP32 (CH340/CP2102)
3. Pastikan baud rate = 115200
4. Coba refresh ports

### Issue: LED tidak menyala saat ON ditekan
**Solution:**
1. Check GPIO wiring (sesuai spec)
2. Verifikasi LED polarity (cathode ke GND)
3. Cek resistor warna (harus 220Ω)
4. Monitor console untuk error messages

### Issue: Pushbutton tidak detect
**Solution:**
1. Pastikan GPIO25/26 terhubung ke button
2. Cek button satunya ke GND
3. Lihat console untuk "PUSHBUTTON X PRESS"
4. Coba manual test dengan "Get Status"

### Issue: GUI konsol penuh/lag
**Solution:**
1. Klik "Clear Console" untuk reset
2. Bps rate normal di 115200 (jangan kebesaran)

---

## 📚 File Structure

```
ESP32_01_UART_Echo/
├── src/
│   └── main.cpp              ← Firmware ESP32
├── include/
│   └── (header files jika ada)
├── platformio.ini            ← PlatformIO config
├── GUI/
│   └── main.py              ← Python GUI PyQt5
├── README.md                ← Overview & setup
├── WIRING.md                ← Detailed wiring spec
└── WIRING_DIAGRAM.md        ← Visual diagrams
```

---

## 📞 Support & References

### dokumentasi Oficial:
- **ESP32 GPIO**: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/hw-reference/esp32_devkitc.html
- **PlatformIO**: https://platformio.org/install/ide?install=vscode
- **PyQt5**: https://doc.qt.io/qtforpython/

### Tutorial External:
- Arduino Board Setup
- UART Serial Communication
- GPIO Pull-up Resistor Concept

---

## ✅ Verification Checklist

- [x] Firmware compile & upload successful
- [x] GUI Python syntax valid
- [x] Wiring diagram provided
- [x] Pushbutton voltage level verified (3.3V) ✅
- [x] GPIO pin config correct
- [x] UART communication working
- [x] Toggle functionality implemented
- [x] Debouncing logic robust
- [x] Safety calculations verified
- [x] Complete documentation

---

## 🎓 Learning Outcomes

Setelah project ini, Anda akan memahami:
1. ✅ GPIO digital I/O pada ESP32
2. ✅ UART serial communication
3. ✅ Pull-up & pull-down resistors
4. ✅ Button debouncing techniques
5. ✅ LED control dengan current limiting resistors
6. ✅ Serial communication protocol design
7. ✅ Python GUI dengan PyQt5
8. ✅ Hardware-software integration
9. ✅ Voltage level compatibility
10. ✅ Real-time system monitoring

---

## 📄 License

Educational Project - Praktikum Sistem Embedded

---

**Last Updated:** Maret 2026  
**Version:** 2.0 (Toggle Mode + Improved Debouncing)  
**Status:** ✅ PRODUCTION READY

