import serial
import time

class SensorManager:
    def __init__(self, port, baud_rate=9600):
        self.port = port
        self.baud_rate = baud_rate
        self.ser = None

    def connect(self):
        try:
            self.ser = serial.Serial(self.port, self.baud_rate, timeout=1)
            time.sleep(2) # Arduinoの再起動待ち
            print(f"Connected to sensor on {self.port}")
            return True
        except Exception as e:
            print(f"Failed to connect to sensor: {e}")
            return False

    def read_data(self):
        if self.ser and self.ser.in_waiting > 0:
            try:
                line = self.ser.readline().decode('utf-8').strip()
                return line
            except Exception as e:
                print(f"Error reading sensor data: {e}")
        return None

    def close(self):
        if self.ser:
            self.ser.close()
