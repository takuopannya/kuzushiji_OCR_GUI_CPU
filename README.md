# KUZUSHIJI OCR GUI. CPU Ver.

[English follows Japanese](#kuzushiji-ocr-app-english)

**「NDL Koten OCR (CLI) は高精度だけど、コマンドライン操作は難しそう…」**

そんな方のためのアプリケーションです。
本アプリは、国立国会図書館が開発した高精度なOCRエンジン（ndlkotenocr）を、誰でも簡単に使えるように**使いやすいGUI（グラフィカルユーザーインターフェース）**でラップしました。
ブラウザ上で画像をドラッグ＆ドロップするだけの直感的な操作で、くずし字資料をテキスト化できます。

![Kuzushiji OCR App GUI](static/images/gui_screenshot.png)

## 特徴

*   **直感的なGUI操作**: コマンド入力を一切行わずに、マウス操作だけでOCRを実行できます。
*   **高精度なOCR**: エンジンには実績のある「ndlkotenocr」を使用。
*   **使いやすいUI**: 画像のアップロードから結果の確認・修正まで、ブラウザで完結します。
*   **バッチ処理**: 画像1枚から大量のフォルダ処理まで対応。
*   **ローカル実行**: データは外部に送信されず、ご自身のPC内で安全に処理されます。
*   **CPU対応**: GPUがなくてもCPUで動作します。

## 必要要件

*   **OS**: Windows (Windows 10/11)
*   **CPU**: 一般的なCPUで動作可能（GPU不要）
*   **Python環境**: Anaconda または Miniconda

## インストール方法

1.  **リポジトリのクローン**
    ```bash
    git clone https://github.com/your-username/kuzushi_ocr.git
    cd kuzushi_ocr
    ```

2.  **Conda環境の作成**
    推奨されるPythonバージョンは3.10です。
    ```bash
    conda create -n kuzushi_ocr python=3.10
    conda activate kuzushi_ocr
    ```

3.  **依存関係のインストール**
    付属のバッチスクリプトを使用して、PyTorch (CPU版) やその他のライブラリをインストールします。
    ```cmd
    install_deps_conda.bat
    ```
    ※ `install_deps_conda.bat` は `torch` (CPU版), `mmcv`, `ndlkotenocr_cli` などを自動的にセットアップします。

4.  **モデルファイルのダウンロード**
    リポジトリにはモデルを含めていません。以下で自動取得します。
    ```bash
    python setup_models.py
    ```
    ダウンロード先: `ndlkotenocr_cli/src/ndl_kotenseki_layout/models/` と `ndlkotenocr_cli/src/text_kotenseki_recognition/model-ver2/`

### 公開時に含めないもの
- 実行時生成物: `uploads/`, `outputs/`, `app.log`
- 大容量モデル: `ndl_kotenocr_cli/src/ndl_kotenseki_layout/models/*.pth`, `ndl_kotenocr_cli/src/text_kotenseki_recognition/model-ver2/` など（`setup_models.py` で取得）
- テスト用画像や私的データ: `test_image.jpg` 等

## 使い方

![Usage Step](static/images/gui_screenshot.png)

1.  **アプリの起動**
    `run_app.bat` をダブルクリックするだけで起動します。

2.  **ブラウザでアクセス**
    自動的（または手動）にブラウザで `http://localhost:8000` を開きます。

3.  **OCRの実行**
    *   **単ファイル処理**: 「画像をアップロード」または枠内に画像をドラッグ＆ドロップします。即座にOCRが始まり、右側にテキスト結果が表示されます。
    *   **フォルダ一括処理**: 「フォルダ一括処理」タブに切り替え、対象のフォルダパスを入力して実行します。
    *   結果は画面上で直接編集・保存できます。

## 注意事項

*   CPU版では処理速度がGPU版と比較して遅くなる場合があります。
*   大量の画像を処理する場合は、処理に時間がかかる可能性があります。

## ライセンス / クレジット

本プロジェクトは [ndl-lab/ndlkotenocr_cli](https://github.com/ndl-lab/ndlkotenocr_cli) を使用しています。
各モデルやライブラリのライセンスに従ってご利用ください。

---

<a id="kuzushiji-ocr-app-english"></a>
# KUZUSHIJI OCR GUI. CPU Ver. (English)

**"NDL Koten OCR (CLI) is accurate, but the command line is too hard..."**

This application solves that problem.
It provides a **User-Friendly GUI (Graphical User Interface)** for the high-accuracy "ndlkotenocr" engine developed by the National Diet Library.
You can digitize Kuzushiji (classical Japanese script) simply by dragging and dropping images in your browser, without typing a single command.

![Kuzushiji OCR App GUI](static/images/gui_screenshot.png)

## Features

*   **Intuitive GUI**: No command-line operations required. Simple mouse interaction.
*   **High-Accuracy OCR**: Powered by the proven "ndlkotenocr" engine.
*   **All-in-One**: Upload, view, and correct results entirely within your browser.
*   **Batch Processing**: Supports single images and batch folder processing.
*   **Local Execution**: Your data remains safe on your local machine; nothing is sent to the cloud.
*   **CPU Support**: Works on CPU without requiring a GPU.

## Prerequisites

*   **OS**: Windows (Windows 10/11)
*   **CPU**: Works on standard CPUs (GPU not required)
*   **Python Environment**: Anaconda or Miniconda

## Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/your-username/kuzushi_ocr.git
    cd kuzushi_ocr
    ```

2.  **Create Conda Environment**
    Python 3.10 is recommended.
    ```bash
    conda create -n kuzushi_ocr python=3.10
    conda activate kuzushi_ocr
    ```

3.  **Install Dependencies**
    Use the provided batch script to install PyTorch (CPU version) and other dependencies.
    ```cmd
    install_deps_conda.bat
    ```
    *Note: `install_deps_conda.bat` sets up `torch` (CPU version), `mmcv`, `ndlkotenocr_cli`, and other requirements automatically.*

## Usage

1.  **Start the Application**
    Double-click `run_app.bat`.

2.  **Access in Browser**
    Open `http://localhost:8000` (if it doesn't open automatically).

3.  **Running OCR**
    *   **Single File**: Click "Upload Image" or drag & drop your file. OCR starts immediately, and the text result appears on the right.
    *   **Batch Processing**: Switch to the "Batch" tab to process entire folders.
    *   You can edit and save the results directly in the browser.

## Notes

*   CPU version may be slower compared to GPU version.
*   Processing large batches of images may take considerable time.

## Credits / License

This project uses [ndl-lab/ndlkotenocr_cli](https://github.com/ndl-lab/ndlkotenocr_cli).
Please use in accordance with the licenses of the respective models and libraries.
