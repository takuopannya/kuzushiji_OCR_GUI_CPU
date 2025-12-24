@echo off
set PYTHON=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\python.exe
set PIP=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\Scripts\pip.exe
set MIM=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\Scripts\mim.exe

echo Uninstalling current torch...
"%PIP%" uninstall -y torch torchvision torchaudio

echo Installing torch 2.1.2...
"%PIP%" install torch==2.1.2 torchvision==0.16.2 torchaudio==2.1.2 --index-url https://download.pytorch.org/whl/cu118
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing mmcv...
"%MIM%" install "mmcv>=2.0.0"
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing remaining dependencies...
"%PIP%" install -r ndlkotenocr_cli/requirements.txt
"%PIP%" install -r requirements.txt

echo Done.
