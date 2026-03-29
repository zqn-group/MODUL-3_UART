import sys
import serial
import serial.tools.list_ports
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QGroupBox, QGridLayout,
    QTextEdit, QSpinBox, QCheckBox, QMessageBox, QScrollArea
)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QObject, QPropertyAnimation, QRect
from PyQt5.QtGui import QFont, QIcon, QColor, QPixmap, QLinearGradient, QPainter
from PyQt5.QtCore import QThread, QEasingCurve

# Bright Cloud Theme Stylesheet - Modern & Animated
DARK_STYLESHEET = """
QMainWindow {
    background: qlineargradient(x1:0, y1:0, x2:0.5, y2:1,
                                stop:0 #667eea, stop:0.5 #764ba2, stop:1 #f093fb);
    color: #ffffff;
}

QWidget {
    background: transparent;
    color: #2c3e50;
}

QGroupBox {
    border: none;
    border-radius: 20px;
    margin-top: 15px;
    padding-top: 20px;
    padding-left: 15px;
    padding-right: 15px;
    padding-bottom: 15px;
    color: #2c3e50;
    font-weight: bold;
    font-size: 13px;
    background-color: rgba(255, 255, 255, 0.90);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 20px;
    padding: 0 5px 0 5px;
    background-color: transparent;
}

QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #667eea, stop:1 #764ba2);
    color: #ffffff;
    border: none;
    border-radius: 15px;
    padding: 12px 20px;
    font-weight: bold;
    font-size: 11px;
    box-shadow: 0 8px 16px rgba(102, 126, 234, 0.4);
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #764ba2, stop:1 #f093fb);
    box-shadow: 0 12px 24px rgba(102, 126, 234, 0.6);
    padding: 12px 20px;
}

QPushButton:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #5f3ba3, stop:1 #e67fe0);
    box-shadow: inset 0 4px 8px rgba(0, 0, 0, 0.2);
    padding: 14px 20px 10px 20px;
}

QPushButton:disabled {
    background-color: #CCCCCC;
    color: #888888;
    box-shadow: none;
}

QPushButton#ledOnBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #11998e, stop:1 #38ef7d);
    border: none;
    border-radius: 15px;
    box-shadow: 0 8px 16px rgba(17, 153, 142, 0.4);
}

QPushButton#ledOnBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #38ef7d, stop:1 #11998e);
    box-shadow: 0 12px 24px rgba(17, 153, 142, 0.6);
}

QPushButton#ledOffBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #eb3349, stop:1 #f45c43);
    border: none;
    border-radius: 15px;
    box-shadow: 0 8px 16px rgba(235, 51, 73, 0.4);
}

QPushButton#ledOffBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #f45c43, stop:1 #eb3349);
    box-shadow: 0 12px 24px rgba(235, 51, 73, 0.6);
}

QPushButton#allOnBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #11998e, stop:1 #38ef7d);
    border: none;
    border-radius: 15px;
    font-size: 12px;
    font-weight: bold;
    box-shadow: 0 8px 16px rgba(17, 153, 142, 0.4);
}

QPushButton#allOnBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #38ef7d, stop:1 #11998e);
    box-shadow: 0 12px 24px rgba(17, 153, 142, 0.6);
}

QPushButton#allOffBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #eb3349, stop:1 #f45c43);
    border: none;
    border-radius: 15px;
    font-size: 12px;
    font-weight: bold;
    box-shadow: 0 8px 16px rgba(235, 51, 73, 0.4);
}

QPushButton#allOffBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #f45c43, stop:1 #eb3349);
    box-shadow: 0 12px 24px rgba(235, 51, 73, 0.6);
}

QComboBox {
    background-color: #FFFFFF;
    color: #2c3e50;
    border: 2px solid #667eea;
    border-radius: 12px;
    padding: 8px 12px;
    font-weight: bold;
    box-shadow: 0 4px 8px rgba(102, 126, 234, 0.2);
}

QComboBox::drop-down {
    border: none;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #667eea, stop:1 #764ba2);
    width: 35px;
    border-radius: 0 10px 10px 0;
}

QComboBox::down-arrow {
    image: none;
}

QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    color: #2c3e50;
    selection-background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                          stop:0 #667eea, stop:1 #764ba2);
    selection-color: #FFFFFF;
    border: 2px solid #667eea;
    border-radius: 12px;
}

QTextEdit {
    background-color: #1a1a2e;
    color: #00ff88;
    border: 2px solid #667eea;
    border-radius: 12px;
    font-family: Courier New;
    font-size: 10px;
    padding: 8px;
    box-shadow: 0 4px 8px rgba(102, 126, 234, 0.2);
}

QLabel {
    color: #2c3e50;
    font-weight: 500;
    background: transparent;
}

QSpinBox {
    background-color: #FFFFFF;
    color: #2c3e50;
    border: 2px solid #667eea;
    border-radius: 12px;
    padding: 8px;
    font-weight: bold;
    box-shadow: 0 4px 8px rgba(102, 126, 234, 0.2);
}

QCheckBox {
    color: #2c3e50;
    font-weight: bold;
    background: transparent;
}

QCheckBox::indicator {
    width: 20px;
    height: 20px;
    border-radius: 8px;
}

QCheckBox::indicator:checked {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #11998e, stop:1 #38ef7d);
    border: 2px solid #11998e;
}

QCheckBox::indicator:unchecked {
    background-color: #FFFFFF;
    border: 2px solid #BDC3C7;
}

QScrollBar:vertical {
    border: none;
    background: rgba(255, 255, 255, 0.5);
    width: 14px;
    border-radius: 7px;
}

QScrollBar::handle:vertical {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #667eea, stop:1 #764ba2);
    border-radius: 7px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #764ba2, stop:1 #f093fb);
}
"""

class SerialWorker(QObject):
    data_received = pyqtSignal(str)
    connection_status = pyqtSignal(bool)
    
    def __init__(self):
        super().__init__()
        self.serial_port = None
        self.is_connected = False
    
    def connect_serial(self, port, baudrate):
        try:
            self.serial_port = serial.Serial(port, baudrate, timeout=1)
            # Give ESP32 time to reset and initialize
            import time
            time.sleep(2)
            # Clear any existing data in buffer
            if self.serial_port.in_waiting:
                self.serial_port.reset_input_buffer()
            self.is_connected = True
            self.connection_status.emit(True)
            return True
        except Exception as e:
            self.is_connected = False
            self.connection_status.emit(False)
            self.data_received.emit(f"Connection error: {str(e)}")
            return False
    
    def disconnect_serial(self):
        if self.serial_port and self.serial_port.is_open:
            self.serial_port.close()
            self.is_connected = False
            self.connection_status.emit(False)
    
    def send_command(self, command):
        if self.is_connected and self.serial_port:
            try:
                self.serial_port.write((command + '\n').encode())
                self.serial_port.flush()  # Flush buffer to ensure data is sent
                self.data_received.emit(f">> Sent: {command}")
            except Exception as e:
                self.data_received.emit(f"Error sending: {str(e)}")
    
    def read_response(self):
        if self.is_connected and self.serial_port and self.serial_port.in_waiting:
            try:
                response = self.serial_port.readline().decode().strip()
                if response:
                    self.data_received.emit(f"<< {response}")
            except UnicodeDecodeError as e:
                self.data_received.emit(f"Error: Invalid character received")
            except Exception as e:
                self.data_received.emit(f"Error reading: {str(e)}")


class LEDControlGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.serial_worker = SerialWorker()
        self.init_ui()
        self.setup_timers()
    
    def init_ui(self):
        self.setWindowTitle("🚀 ESP32 LED Control - Modern Animated 🌈")
        self.setGeometry(100, 100, 900, 1000)
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        
        # Connection Section
        conn_group = QGroupBox("Connection Settings", main_widget)
        conn_layout = QHBoxLayout()
        
        QLabel_port = QLabel("Serial Port:")
        QLabel_port.setStyleSheet("font-weight: bold;")
        self.port_combo = QComboBox()
        self.port_combo.addItems(self.get_available_ports())
        self.port_combo.setMinimumWidth(150)
        
        QLabel_baud = QLabel("Baud Rate:")
        QLabel_baud.setStyleSheet("font-weight: bold;")
        self.baud_spin = QSpinBox()
        self.baud_spin.setValue(115200)
        self.baud_spin.setRange(9600, 921600)
        self.baud_spin.setMinimumWidth(120)
        
        self.connect_btn = QPushButton("Connect")
        self.connect_btn.setMinimumWidth(100)
        self.connect_btn.clicked.connect(self.connect_serial)
        
        self.disconnect_btn = QPushButton("Disconnect")
        self.disconnect_btn.setMinimumWidth(100)
        self.disconnect_btn.setEnabled(False)
        self.disconnect_btn.clicked.connect(self.disconnect_serial)
        
        self.refresh_btn = QPushButton("Refresh Ports")
        self.refresh_btn.setMinimumWidth(100)
        self.refresh_btn.clicked.connect(self.refresh_ports)
        
        conn_layout.addWidget(QLabel_port)
        conn_layout.addWidget(self.port_combo)
        conn_layout.addWidget(QLabel_baud)
        conn_layout.addWidget(self.baud_spin)
        conn_layout.addWidget(self.connect_btn)
        conn_layout.addWidget(self.disconnect_btn)
        conn_layout.addWidget(self.refresh_btn)
        conn_layout.addStretch()
        
        conn_group.setLayout(conn_layout)
        main_layout.addWidget(conn_group)
        
        # Status Section
        status_group = QGroupBox("Connection Status", main_widget)
        status_layout = QHBoxLayout()
        
        self.status_label = QLabel("🔴 Disconnected")
        self.status_label.setStyleSheet("color: #f45c43; font-weight: bold; font-size: 13px; background: transparent;")
        
        status_layout.addWidget(self.status_label)
        status_layout.addStretch()
        status_group.setLayout(status_layout)
        main_layout.addWidget(status_group)
        
        # LED Control Section
        led_group = QGroupBox("LED Control", main_widget)
        led_layout = QGridLayout()
        
        # LED 1 Control
        led1_label = QLabel("LED 1:")
        led1_label.setStyleSheet("font-weight: bold; font-size: 12px;")
        led1_on_btn = QPushButton("ON")
        led1_on_btn.setObjectName("ledOnBtn")
        led1_on_btn.setMinimumHeight(40)
        led1_on_btn.clicked.connect(lambda: self.send_command("LED1_ON"))
        
        led1_off_btn = QPushButton("OFF")
        led1_off_btn.setObjectName("ledOffBtn")
        led1_off_btn.setMinimumHeight(40)
        led1_off_btn.clicked.connect(lambda: self.send_command("LED1_OFF"))
        
        self.led1_status = QLabel("✗ LED 1: OFF")
        self.led1_status.setStyleSheet("color: #f45c43; font-weight: bold; font-size: 12px; background: transparent;")
        
        led_layout.addWidget(led1_label, 0, 0)
        led_layout.addWidget(led1_on_btn, 0, 1)
        led_layout.addWidget(led1_off_btn, 0, 2)
        led_layout.addWidget(self.led1_status, 0, 3)
        
        # LED 2 Control
        led2_label = QLabel("LED 2:")
        led2_label.setStyleSheet("font-weight: bold; font-size: 12px;")
        led2_on_btn = QPushButton("ON")
        led2_on_btn.setObjectName("ledOnBtn")
        led2_on_btn.setMinimumHeight(40)
        led2_on_btn.clicked.connect(lambda: self.send_command("LED2_ON"))
        
        led2_off_btn = QPushButton("OFF")
        led2_off_btn.setObjectName("ledOffBtn")
        led2_off_btn.setMinimumHeight(40)
        led2_off_btn.clicked.connect(lambda: self.send_command("LED2_OFF"))
        
        self.led2_status = QLabel("✗ LED 2: OFF")
        self.led2_status.setStyleSheet("color: #f45c43; font-weight: bold; font-size: 12px; background: transparent;")
        
        led_layout.addWidget(led2_label, 1, 0)
        led_layout.addWidget(led2_on_btn, 1, 1)
        led_layout.addWidget(led2_off_btn, 1, 2)
        led_layout.addWidget(self.led2_status, 1, 3)
        
        led_group.setLayout(led_layout)
        main_layout.addWidget(led_group)
        
        # Console/Log Section
        console_group = QGroupBox("Console", main_widget)
        console_layout = QVBoxLayout()
        
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setMinimumHeight(250)
        
        console_clear_btn = QPushButton("Clear Console")
        console_clear_btn.setMinimumWidth(100)
        console_clear_btn.clicked.connect(self.clear_console)
        
        console_btn_layout = QHBoxLayout()
        console_btn_layout.addStretch()
        console_btn_layout.addWidget(console_clear_btn)
        
        console_layout.addWidget(self.console)
        console_layout.addLayout(console_btn_layout)
        console_group.setLayout(console_layout)
        main_layout.addWidget(console_group)
        
        main_widget.setLayout(main_layout)
        
        # Apply dark theme
        app = QApplication.instance()
        app.setStyle('Fusion')
        app.setStyleSheet(DARK_STYLESHEET)
        
        # Connect serial worker signals
        self.serial_worker.data_received.connect(self.on_data_received)
        self.serial_worker.connection_status.connect(self.on_connection_status)
        
        self.log("🚀 ESP32 LED Control Application started! 🌈")
        self.log("🎯 Select COM port and click Connect")
        self.log("━" * 40)
    
    def setup_timers(self):
        self.read_timer = QTimer()
        self.read_timer.timeout.connect(self.read_serial_data)
        self.read_timer.start(100)
    
    def get_available_ports(self):
        ports = serial.tools.list_ports.comports()
        return [port.device for port in ports] if ports else ["No ports available"]
    
    def refresh_ports(self):
        self.port_combo.clear()
        self.port_combo.addItems(self.get_available_ports())
        self.log("🔄 Serial ports refreshed!")
    
    def connect_serial(self):
        port = self.port_combo.currentText()
        baudrate = self.baud_spin.value()
        
        if "No ports" in port:
            QMessageBox.warning(self, "Error", "No serial ports available!")
            return
        
        if self.serial_worker.connect_serial(port, baudrate):
            self.connect_btn.setEnabled(False)
            self.disconnect_btn.setEnabled(True)
            self.port_combo.setEnabled(False)
            self.baud_spin.setEnabled(False)
            self.log(f"✅ Connected to {port} at {baudrate} bps")
            self.log("📡 Ready to control LED!")
            self.send_command("STATUS")
        else:
            QMessageBox.critical(self, "⚠️ Connection Error", "Failed to connect to serial port!")
    
    def disconnect_serial(self):
        self.serial_worker.disconnect_serial()
        self.connect_btn.setEnabled(True)
        self.disconnect_btn.setEnabled(False)
        self.port_combo.setEnabled(True)
        self.baud_spin.setEnabled(True)
        self.log("❌ Disconnected from serial port")
    
    def send_command(self, command):
        if self.serial_worker.is_connected:
            self.serial_worker.send_command(command)
        else:
            QMessageBox.warning(self, "Error", "Not connected to ESP32!")
    
    def read_serial_data(self):
        self.serial_worker.read_response()
    
    def on_data_received(self, data):
        self.log(data)
        
        # Convert to uppercase for case-insensitive matching
        data_upper = data.upper()
        
        # Update LED status from response
        if data_upper.startswith("LED1:"):
            if "ON" in data_upper:
                self.led1_status.setText("✓ LED 1: ON")
                self.led1_status.setStyleSheet("color: #38ef7d; font-weight: bold; font-size: 12px;")
                self.animate_label(self.led1_status)
            elif "OFF" in data_upper:
                self.led1_status.setText("✗ LED 1: OFF")
                self.led1_status.setStyleSheet("color: #f45c43; font-weight: bold; font-size: 12px;")
        
        if data_upper.startswith("LED2:"):
            if "ON" in data_upper:
                self.led2_status.setText("✓ LED 2: ON")
                self.led2_status.setStyleSheet("color: #38ef7d; font-weight: bold; font-size: 12px;")
                self.animate_label(self.led2_status)
            elif "OFF" in data_upper:
                self.led2_status.setText("✗ LED 2: OFF")
                self.led2_status.setStyleSheet("color: #f45c43; font-weight: bold; font-size: 12px;")
        
        # Parse STATUS response: STATUS:LED1=X|LED2=X|PB1=X|PB2=X
        if "STATUS:" in data_upper:
            try:
                parts = data.split(':')[1].split('|')
                for part in parts:
                    part_upper = part.upper()
                    if 'LED1=' in part_upper:
                        # Extract value after '=' sign
                        led1_val = part.split('=')[1].strip() == '1'
                        self.led1_status.setText("✓ LED 1: ON" if led1_val else "✗ LED 1: OFF")
                        self.led1_status.setStyleSheet("color: #38ef7d; font-weight: bold; font-size: 12px;" if led1_val else "color: #f45c43; font-weight: bold; font-size: 12px;")
                    elif 'LED2=' in part_upper:
                        # Extract value after '=' sign
                        led2_val = part.split('=')[1].strip() == '1'
                        self.led2_status.setText("✓ LED 2: ON" if led2_val else "✗ LED 2: OFF")
                        self.led2_status.setStyleSheet("color: #38ef7d; font-weight: bold; font-size: 12px;" if led2_val else "color: #f45c43; font-weight: bold; font-size: 12px;")
            except Exception as e:
                self.log(f"⚠️ Error parsing STATUS: {str(e)}")
    
    def animate_label(self, label):
        """Animasi pulse untuk label"""
        original_font = label.font()
        original_font.setPointSize(original_font.pointSize() + 2)
        label.setFont(original_font)
        QTimer.singleShot(200, lambda: label.setFont(QFont()))
    
    def on_connection_status(self, is_connected):
        if is_connected:
            self.status_label.setText("🟢 Connected")
            self.status_label.setStyleSheet("color: #38ef7d; font-weight: bold; font-size: 12px;")
            self.animate_label(self.status_label)
        else:
            self.status_label.setText("🔴 Disconnected")
            self.status_label.setStyleSheet("color: #f45c43; font-weight: bold; font-size: 12px;")
    
    def log(self, message):
        self.console.append(message)
        # Auto-scroll to bottom
        scrollbar = self.console.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
    
    def clear_console(self):
        self.console.clear()
    
    def closeEvent(self, event):
        self.disconnect_serial()
        event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    gui = LEDControlGUI()
    gui.show()
    sys.exit(app.exec_())
