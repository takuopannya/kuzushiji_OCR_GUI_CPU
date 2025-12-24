@echo off
set PYTHON=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\python.exe
set PIP=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\Scripts\pip.exe
set MIM=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\Scripts\mim.exe

echo Uninstalling mmcv...
"%PIP%" uninstall -y mmcv

echo Installing mmcv 2.1.0...
"%MIM%" install "mmcv==2.1.0"
if %errorlevel% neq 0 exit /b %errorlevel%

echo Done.
