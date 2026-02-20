
@echo off
echo --- Rani Assistant: PUSH UPDATE (Google-Like Fix) ---
echo.
echo This script will transfer the modified Intelligence Core files to your Pi.
echo Targets: speech_utils.py, info_utils.py, query_processor.py, llm_interface.py
echo.

set /p IP="Enter Raspberry Pi IP (e.g., 192.168.Xx.Xx): "
if "%IP%"=="" set IP=192.168.29.122

set /p RUSER="Enter Pi Username (default: raspberrypi4): "
if "%RUSER%"=="" set RUSER=raspberrypi4

echo.
echo [1/2] Transferring Code to %RUSER%@%IP%...
scp "speech_utils.py" "info_utils.py" "query_processor.py" "llm_interface.py" "main.py" "expand_instant_gk.py" "apply_update.sh" "%RUSER%@%IP%:~/amd/"

echo.
echo [2/2] Transfer Complete.
echo.
echo NOW: SSH into your Pi and run:
echo -----------------------------------------------------
echo ssh %RUSER%@%IP%
echo cd amd
echo bash apply_update.sh
echo -----------------------------------------------------
echo.
pause
