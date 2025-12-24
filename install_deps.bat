@echo off
echo Installing openmim...
.\.venv\Scripts\pip.exe install openmim
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing mmcv...
.\.venv\Scripts\mim.exe install mmcv>=2.0.0
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing ndlkotenocr dependencies...
.\.venv\Scripts\pip.exe install -r ndlkotenocr_cli/requirements.txt
if %errorlevel% neq 0 exit /b %errorlevel%

echo Installing app dependencies...
.\.venv\Scripts\pip.exe install -r requirements.txt
if %errorlevel% neq 0 exit /b %errorlevel%

echo Done.
