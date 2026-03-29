# 🚀 ESP32 LED Control GUI - Modern Animated Interface 🌈

Aplikasi GUI Python yang modern dan animated untuk mengontrol 2 LED pada ESP32 dan monitoring push button (BOOT button) melalui komunikasi UART dengan desain yang smooth dan asyik!

## ✨ Features

- **🌈 Modern Animated Theme** - Interface dengan gradient warna indah (purple → pink) dan efek shadow
- **✨ Smooth Animations** - Button hover effects, label animations, dan transisi yang halus
- **🎛️ Kontrol 2 LED** - ON/OFF individual untuk LED 1 dan LED 2 dengan status indicator
- **⚡ Mode Kontrol** - Kontrol semua LED ON/OFF sekaligus dengan tombol gradient yang menarik
- **🔘 Button Monitor** - Monitoring status BOOT button real-time dengan animasi pulse
- **� External Pushbutton Monitor** - Monitor 2 external pushbutton (GPIO25, GPIO26) dengan tampilan real-time
- **�📊 Status Real-time** - Tampilan status LED dan button dengan color animation
- **📋 Console Log** - Semua komunikasi tercatat dengan emoji yang fun dan visual menarik
- **🎯 COM Port Support** - Koneksi mudah via COM port dengan detection otomatis

## 📋 Requirements

- Python 3.7+
- PyQt5
- pySerial

### 3. Jalankan Aplikasi GUI

```bash
python main.py
```
```
LED 1           → GPIO16
LED 2           → GPIO17
Pushbutton 1    → GPIO25 (External Pushbutton)
Pushbutton 2    → GPIO26 (External Pushbutton)
TX (→ PC)       → GPIO1 (UART TX)
RX (← PC)       → GPIO3 (UART RX)
```

### Koneksi FTDI (USB to Serial Module)
```
FTDI Module          ESP32
──────────────────────────
GND ─────────────── GND
VCC (3.3V) ──────── 3.3V
TX ───────────────→ GPIO3 (RX)
RX ←─────────────── GPIO1 (TX)
```

**Catatan FTDI:**
- Gunakan FTDI 3.3V version untuk kompatibilitas dengan ESP32
- Jika menggunakan FTDI 5V version, gunakan level shifter
- FTDI berfungsi sebagai alternative ke USB cable bawaan ESP32

## 🔌 Wiring Diagram

### Option 1: Built-in USB Serial (Direct USB Cable)
```
┌─────────────────────────────────────────────────────────┐
│                    ESP32 Board                           │
│                                                           │
│  GND ──────  GND (Ground)                               │
│  3.3V                                                     │
│  GPIO16 ────  LED 1 (+) - [Resistor] - GND              │
│  GPIO17 ────  LED 2 (+) - [Resistor] - GND              │
│  GPIO25 ────  Pushbutton 1 - [Other leg to GND]         │
│  GPIO26 ────  Pushbutton 2 - [Other leg to GND]         │
│  GPIO1  ────  TX (built-in USB)                         │
│  GPIO3  ────  RX (built-in USB)                         │
│      ↓                                                     │
│   [USB Type-C/Micro] ↔ PC/Laptop                        │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

### Option 2: FTDI Module Connection (Alternative)
```
┌─────────────────────────────────────────────────────────┐
│                    ESP32 Board                           │
│                                                           │
│  GND ──────  GND ─────────→ [FTDI GND]                   │
│  3.3V ─────  3.3V ────────→ [FTDI VCC]                   │
│  GPIO16 ────  LED 1 (+) - [Resistor] - GND              │
│  GPIO17 ────  LED 2 (+) - [Resistor] - GND              │
│  GPIO25 ────  Pushbutton 1 - [Other leg to GND]         │
│  GPIO26 ────  Pushbutton 2 - [Other leg to GND]         │
│  GPIO1 (TX) ─────────────→ [FTDI RX Pin]                │
│  GPIO3 (RX) ←─────────────  [FTDI TX Pin]               │
│                                    ↓                       │
│                            [FTDI USB] ↔ PC/Laptop       │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

**LED Setup (per LED):**
- GPIO16/17 → [Resistor 220Ω] → [LED] → GND

**Pushbutton Setup (per button):**
- GPIO25/26 → [Pushbutton] → GND

**FTDI Module Pinout (FT232RL/FT232BL typical):**
```
GND  ←→  Ground
VCC  ←→  Power (3.3V recommended)
TX   ←→  Transmit (to ESP32 RX/GPIO3)
RX   ←→  Receive (from ESP32 TX/GPIO1)
+5V  ←→  Alternative 5V (use with caution)
```

1. Install dependencies:
```bash
cd GUI
pip install -r requirements.txt
```

## 🚀 Cara Penggunaan

### 1. Setup Hardware (ESP32) - ✅ Sudah Ter-Konfigurasi

Perangkat sudah siap! ESP32 menggunakan built-in USB serial connection.

### 2. Upload Program ke ESP32

1. Buka PlatformIO di VS Code
2. Upload program `src/main.cpp` ke ESP32
3. Pastikan serial port terdeteksi

### 3. Jalankan Aplikasi GUI

```bash
python main.py
```

### 4. Gunakan GUI

1. **Pilih Serial Port** - Pilih COM port yang tersedia
2. **Atur Baud Rate** - Default 115200 (sesuai dengan program ESP32)
3. **Click Connect** - Hubungkan ke ESP32
4. **Kontrol LED:**
   - LED 1 ON/OFF - Tombol hijau/merah untuk LED 1
   - LED 2 ON/OFF - Tombol hijau/merah untuk LED 2
   - All LEDs ON - Nyalakan semua LED
   - All LEDs OFF - Matikan semua LED
   - Get Status - Update status terkini

## � FTDI Setup Guide (Alternative Connection)

### Mengapa Menggunakan FTDI?
- Koneksi serial yang lebih stabil
- Jika ESP32 USB port bermasalah
- Untuk prototype atau debugging
- Multiple device serial communication

### FTDI Module Wiring
```
FTDI Module  →  ESP32
────────────────────
GND         →  GND
VCC (3.3V)  →  3.3V
TX          →  GPIO3 (RX)
RX          →  GPIO1 (TX)
```

### Install FTDI Driver
1. **Windows:** Download dari https://www.ftdichip.com/Drivers/VCP.htm
2. **Linux:** `sudo apt-get install ftdi-eeprom libftdi-dev`
3. **macOS:** `brew install libftdi`

### Verify Connection
1. Hubungkan FTDI ke laptop USB
2. Di Device Manager (Windows) atau `lsusb` (Linux) cari "FT232/FT2232"
3. Note COM port number (e.g., COM3, COM4)
4. GUI akan detect PORT otomatis saat di-refresh

### Troubleshooting FTDI
- **Port tidak terdeteksi:**
  - Pastikan driver sudah installed
  - Coba ubah USB cable
  - Restart laptop
  
- **Koneksi disconnect/unstable:**
  - Cek kabel jumper kontaknya
  - Pastikan power VCC stable & GND terhubung baik
  - Gunakan FTDI 3.3V version
  
- **Data corruption/garbage:**
  - Verify baud rate 115200
  - Cek VCC voltage (harus 3.3V)
  - Gunakan shorter cable

## �📡 Protocol Komunikasi

Aplikasi mengirim perintah text melalui UART:

| Command   | Fungsi              |
|-----------|-------------------|
| LED1_ON   | Nyalakan LED 1     |
| LED1_OFF  | Matikan LED 1      |
| LED2_ON   | Nyalakan LED 2     |
| LED2_OFF  | Matikan LED 2      |
| ALL_ON    | Nyalakan semua LED |
| ALL_OFF   | Matikan semua LED  |
| STATUS    | Baca status semua  |

ESP32 akan mengirim response:
- Konfirmasi perintah
- Status terkini dalam format: `STATUS:LED1=X|LED2=X|PB1=X|PB2=X`
- Push event: `PUSHBUTTON 1 PRESS` atau `PUSHBUTTON 2 PRESS`

## 🎨 Tema Modern & Animated

- **Background Gradient:** Purple (#667eea) → Magenta (#764ba2) → Pink (#f093fb)
- **Panel Cards:** Putih 90% dengan rounded corners 20px dan shadow smooth
- **Buttons:** Gradient colors dengan smooth hover animations
  - **LED ON:** Teal (#11998e) → Hijau (#38ef7d)
  - **LED OFF:** Red (#eb3349) → Orange (#f45c43)
- **Animasi:**
  - ✨ Button hover: Scale & shadow grow
  - ✨ Label pulse: Animasi kecil saat status berubah
  - ✨ Smooth transitions: Semua perubahan smooth tanpa jerky
- **Text Styling:**
  - Status ON: ✓ Hijau cerah (#38ef7d)
  - Status OFF: ✗ Merah cerah (#f45c43)
  - Status Connected: 🟢 Hijau
  - Status Disconnected: 🔴 Merah
- **Console:** Dark background dengan green text untuk visibility

## 📝 Console Log

Semua komunikasi ditampilkan di console dengan emoji yang fun:
- `🚀 Application started` - Aplikasi mulai
- `🔄 Serial ports refreshed` - Port refreshed
- `✅ Connected to COM...` - Koneksi berhasil
- `📡 Ready to control LED` - Siap kontrol
- `>> Sent: COMMAND` - Perintah yang dikirim
- `<< Response` - Response dari ESP32
- `❌ Disconnected` - Disconnect

## 🔘 Button Monitoring

### External Pushbutton 1 & 2 (GPIO25, GPIO26)
- Ketika Pushbutton 1 ditekan: GUI akan menampilkan **"⚡ PUSHBUTTON 1 PRESS ⚡"** dengan animasi
- Ketika Pushbutton 2 ditekan: GUI akan menampilkan **"⚡ PUSHBUTTON 2 PRESS ⚡"** dengan animasi
- Status kembali normal setelah 500ms
- Console log akan mencatat setiap press event

## ⚙️ Troubleshooting

**Tidak dapat connect?**
- Pastikan ESP32 sudah ter-upload dengan program yang benar
- Periksa driver USB ESP32 sudah terinstall
- Coba refresh ports dan pilih port yang benar

**Serial port tidak terdeteksi?**
- Klik "Refresh Ports"
- Pastikan kabel USB terhubung dengan baik

**LED tidak menyala?**
- Periksa konfigurasi GPIO (LED1_PIN dan LED2_PIN di main.cpp)
- Pastikan resistor pull-down sudah terpasang dengan benar

**Pushbutton tidak terdeteksi?**
- Pastikan pushbutton terhubung ke GPIO25 dan GPIO26 dengan benar
- Periksa GND connection
- Coba tekan pushbutton berkali-kali (debounce delay 50ms)
- Klik "Get Status" untuk update display

**Pushbutton press tidak tampil?**
- Buka Serial Monitor untuk verify message "PUSHBUTTON 1/2 PRESS" terkirim
- Pastikan debounce delay tidak terlalu lama
- Cek physical connection pushbutton

**FTDI Module Issue:**
- Port tidak terdeteksi: Install FTDI driver, coba USB port lain
- Koneksi sering putus: Cek VCC/GND connection, gunakan kabel lebih pendek
- Data error/garbage: Verify baud rate 115200, cek tegangan 3.3V

## 💡 Tips

- Klik "Get Status" untuk update display jika status tidak sinkron
- Console log membantu debugging komunikasi
- Close aplikasi akan otomatis disconnect dari ESP32
- Untuk koneksi yang lebih reliable, gunakan FTDI module dengan kabel berkualitas
- FTDI lebih cocok untuk lab/production, USB built-in lebih cocok untuk development

## 📄 File Structure

```
ESP32_01_UART_Echo/
├── src/
│   └── main.cpp          (Program ESP32)
├── platformio.ini
└── GUI/
    ├── main.py           (Aplikasi GUI)
    ├── requirements.txt   (Dependencies)
    └── README.md         (Dokumentasi ini)
```

---

**Author:** Created for Praktikum Sistem Embedded  
**Date:** 2026  
**Version:** 5.1 - FTDI Support Added
**Theme:** 🚀 Modern & Smooth with FTDI Alternative Connection! 🌈

## 📌 Important Notes

- **Pushbutton Active State:** LOW (using INPUT_PULLUP)
- **Debounce Delay:** 50ms (adjustable in code)
- **Baud Rate:** 115200
- **Protocol:** Simple text-based commands via UART
- **GUI Update Rate:** 100ms (reads serial every 100ms)
- **STATUS Format:** `STATUS:LED1=X|LED2=X|PB1=X|PB2=X` (no internal button)
- **Connection Options:** Built-in USB atau FTDI Module
