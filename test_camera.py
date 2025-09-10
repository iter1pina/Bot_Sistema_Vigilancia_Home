import cv2
import sys

def test_camera():
    """Testa se a câmera está funcionando"""
    print("Testando câmera...")
    
    # Tentar diferentes índices de câmera
    for i in range(3):
        print(f"Testando câmera índice {i}...")
        cap = cv2.VideoCapture(i)
        
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f"✅ Câmera {i} funcionando!")
                print(f"Resolução: {frame.shape[1]}x{frame.shape[0]}")
                cap.release()
                return i
            else:
                print(f"❌ Câmera {i} não conseguiu capturar frame")
        else:
            print(f"❌ Câmera {i} não pôde ser aberta")
        
        cap.release()
    
    print("❌ Nenhuma câmera encontrada")
    return None

if __name__ == "__main__":
    camera_index = test_camera()
    if camera_index is not None:
        print(f"\nUse CAMERA_INDEX = {camera_index} no config.py")
    else:
        print("\nVerifique se sua webcam está conectada e funcionando")
        sys.exit(1)
