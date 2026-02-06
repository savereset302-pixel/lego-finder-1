import cv2
import csv
import time
from datetime import datetime
from roboflow import Roboflow
import config
from sensor_utils import SensorManager

def main():
    # Roboflowの初期化
    if not config.ROBOFLOW_API_KEY:
        print("Error: ROBOFLOW_API_KEY not found in .env")
        return

    rf = Roboflow(api_key=config.ROBOFLOW_API_KEY)
    project = rf.workspace().project(config.ROBOFLOW_PROJECT)
    model = project.version(config.ROBOFLOW_VERSION).model

    # センサーの初期化
    sensor = SensorManager(config.SERIAL_PORT, config.BAUD_RATE)
    sensor_connected = sensor.connect()

    # カメラの初期化
    cap = cv2.VideoCapture(config.CAMERA_ID)
    
    print("Starting LEGO Sensing System...")
    print("Press 'q' to quit, 's' to save data.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Roboflowによる推論
            # 頻度を調整する場合はここでカウンターを入れる
            results = model.predict(frame, confidence=40, overlap=30).json()
            
            # 推論結果の描画
            predictions = results.get('predictions', [])
            for pred in predictions:
                x, y, w, h = pred['x'], pred['y'], pred['width'], pred['height']
                label = pred['class']
                conf = pred['confidence']
                
                # バウンディングボックスの描画
                cv2.rectangle(frame, (int(x - w/2), int(y - h/2)), (int(x + w/2), int(y + h/2)), (0, 255, 0), 2)
                cv2.putText(frame, f"{label} {conf:.2f}", (int(x - w/2), int(y - h/2) - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # センサーデータの取得
            sensor_data = "N/A"
            if sensor_connected:
                data = sensor.read_data()
                if data:
                    sensor_data = data
            
            # 画面への表示
            cv2.putText(frame, f"Sensor: {sensor_data}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

            cv2.imshow('LEGO Sensing', frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):
                # データの保存
                save_data(predictions, sensor_data)

    finally:
        cap.release()
        cv2.destroyAllWindows()
        sensor.close()

def save_data(predictions, sensor_val):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "analysis/test_data.csv"
    
    # 予測結果を文字列にまとめる
    pred_summary = "|".join([p['class'] for p in predictions]) if predictions else "None"
    
    with open(filename, mode='a', newline='') as f:
        writer = csv.writer(f)
        # ヘッダーがない場合は作成（初回のみ）
        if f.tell() == 0:
            writer.writerow(["Timestamp", "Predictions", "SensorValue"])
        
        writer.writerow([timestamp, pred_summary, sensor_val])
    print(f"Data saved: {pred_summary}, {sensor_val}")

if __name__ == "__main__":
    main()
