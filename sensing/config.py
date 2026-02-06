import os
from dotenv import load_dotenv

# .envファイルを読み込む
load_dotenv()

# Roboflow設定
ROBOFLOW_API_KEY = os.getenv("ROBOFLOW_API_KEY")
ROBOFLOW_PROJECT = os.getenv("ROBOFLOW_PROJECT")
ROBOFLOW_VERSION = os.getenv("ROBOFLOW_VERSION")

# シリアル通信設定
SERIAL_PORT = os.getenv("SERIAL_PORT", "/dev/tty.usbmodem101")
BAUD_RATE = int(os.getenv("BAUD_RATE", 9600))

# カメラ設定
CAMERA_ID = int(os.getenv("CAMERA_ID", 0))
