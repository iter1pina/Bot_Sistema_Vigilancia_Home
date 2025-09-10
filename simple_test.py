"""
Teste simples para verificar se podemos importar as bibliotecas básicas
"""

def test_imports():
    print("Testando importações...")
    
    try:
        import sys
        print("✅ sys - OK")
    except ImportError as e:
        print(f"❌ sys - ERRO: {e}")
    
    try:
        import os
        print("✅ os - OK")
    except ImportError as e:
        print(f"❌ os - ERRO: {e}")
    
    try:
        import time
        print("✅ time - OK")
    except ImportError as e:
        print(f"❌ time - ERRO: {e}")
    
    try:
        import asyncio
        print("✅ asyncio - OK")
    except ImportError as e:
        print(f"❌ asyncio - ERRO: {e}")
    
    try:
        import cv2
        print("✅ cv2 (OpenCV) - OK")
        print(f"   Versão OpenCV: {cv2.__version__}")
    except ImportError as e:
        print(f"❌ cv2 (OpenCV) - ERRO: {e}")
        print("   Execute: pip install opencv-python")
    
    try:
        import numpy as np
        print("✅ numpy - OK")
        print(f"   Versão NumPy: {np.__version__}")
    except ImportError as e:
        print(f"❌ numpy - ERRO: {e}")
        print("   Execute: pip install numpy")
    
    try:
        from telegram import Bot
        print("✅ telegram - OK")
    except ImportError as e:
        print(f"❌ telegram - ERRO: {e}")
        print("   Execute: pip install python-telegram-bot")
    
    try:
        from PIL import Image
        print("✅ PIL (Pillow) - OK")
    except ImportError as e:
        print(f"❌ PIL (Pillow) - ERRO: {e}")
        print("   Execute: pip install Pillow")
    
    try:
        from dotenv import load_dotenv
        print("✅ dotenv - OK")
    except ImportError as e:
        print(f"❌ dotenv - ERRO: {e}")
        print("   Execute: pip install python-dotenv")
    
    try:
        from ultralytics import YOLO
        print("✅ ultralytics (YOLO) - OK")
    except ImportError as e:
        print(f"❌ ultralytics (YOLO) - ERRO: {e}")
        print("   Execute: pip install ultralytics")

if __name__ == "__main__":
    test_imports()
    print("\n" + "="*50)
    print("Para instalar todas as dependências, execute:")
    print("install_dependencies.bat")
    print("="*50)
