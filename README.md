# LEGO Sensing Project (lego-finder-1)

カメラ（Roboflow）とセンサーを組み合わせた、高精度なレゴパーツ分類システムです。

## プロジェクト構成

- `sensing/`: PCで動作するメインシステム
  - `main.py`: カメラとセンサーの統合制御
  - `sensor_utils.py`: センサーデータ取得ユーティリティ
  - `config.py`: 設定管理（環境変数使用）
- `analysis/`: データ分析用
  - `data_analysis.ipynb`: 収集したデータの分析（Google Colab対応）
- `docs/`: ドキュメント・計画図

## セットアップ

1. ライブラリのインストール:
   ```bash
   pip install -r requirements.txt
   ```
2. `.env` ファイルの作成（`sensing/` 内またはルート）:
   ```env
   ROBOFLOW_API_KEY=your_api_key_here
   ROBOFLOW_PROJECT=your_project_name
   ROBOFLOW_VERSION=your_version_number
   SERIAL_PORT=/dev/tty.usbmodem... (Mac/Linux) または COM3 (Windows)
   ```

## 使い方

1. センサー（Arduino等）を接続
2. `python sensing/main.py` を実行
