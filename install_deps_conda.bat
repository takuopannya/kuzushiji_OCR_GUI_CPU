@echo off
set PYTHON=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\python.exe
set PIP=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\Scripts\pip.exe
set MIM=C:\Users\shin1\anaconda3\envs\kuzushi_ocr\Scripts\mim.exe

echo Installing torch...
"%PIP%" install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing openmim...
"%PIP%" install openmim
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing mmcv...
"%MIM%" install mmcv>=2.0.0
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing ndlkotenocr dependencies...
"%PIP%" install -r ndlkotenocr_cli/requirements.txt
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing app dependencies...
"%PIP%" install -r requirements.txt
if %errorlevel% neq 0 exit /b %errorlevel%

echo Done.
