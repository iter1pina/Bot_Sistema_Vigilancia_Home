@echo off
echo Instalando dependencias do sistema de vigilancia...
echo.

echo Instalando OpenCV...
pip install opencv-python
if %errorlevel% neq 0 (
    echo Erro ao instalar opencv-python
    pause
    exit /b 1
)

echo Instalando NumPy...
pip install numpy
if %errorlevel% neq 0 (
    echo Erro ao instalar numpy
    pause
    exit /b 1
)

echo Instalando Python Telegram Bot...
pip install python-telegram-bot
if %errorlevel% neq 0 (
    echo Erro ao instalar python-telegram-bot
    pause
    exit /b 1
)

echo Instalando Pillow...
pip install Pillow
if %errorlevel% neq 0 (
    echo Erro ao instalar Pillow
    pause
    exit /b 1
)

echo Instalando python-dotenv...
pip install python-dotenv
if %errorlevel% neq 0 (
    echo Erro ao instalar python-dotenv
    pause
    exit /b 1
)

echo Instalando Ultralytics (YOLO)...
pip install ultralytics
if %errorlevel% neq 0 (
    echo Erro ao instalar ultralytics
    pause
    exit /b 1
)

echo.
echo ✅ Todas as dependencias foram instaladas com sucesso!
echo.
echo Agora voce pode executar:
echo python test_camera.py
echo.
pause
