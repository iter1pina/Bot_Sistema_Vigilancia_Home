import cv2
import numpy as np
import logging
from ultralytics import YOLO
from config import Config

class PersonDetector:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.model = None
        self.initialize_model()
    
    def initialize_model(self):
        """Inicializa o modelo YOLO para detecção de pessoas"""
        try:
            # Usar YOLOv8 nano para melhor performance
            self.model = YOLO('yolov8n.pt')
            self.logger.info("Modelo YOLO inicializado com sucesso")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao inicializar modelo YOLO: {e}")
            return False
    
    def detect_persons(self, frame):
        """Detecta pessoas no frame"""
        if self.model is None:
            return False, []
        
        try:
            # Executar detecção
            results = self.model(frame, verbose=False)
            
            persons_detected = []
            person_found = False
            
            for result in results:
                boxes = result.boxes
                if boxes is not None:
                    for box in boxes:
                        # Classe 0 é 'person' no COCO dataset
                        if int(box.cls[0]) == 0 and float(box.conf[0]) >= Config.PERSON_CONFIDENCE:
                            person_found = True
                            
                            # Extrair coordenadas da bounding box
                            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                            confidence = float(box.conf[0])
                            
                            persons_detected.append({
                                'bbox': (int(x1), int(y1), int(x2), int(y2)),
                                'confidence': confidence
                            })
            
            return person_found, persons_detected
        
        except Exception as e:
            self.logger.error(f"Erro na detecção de pessoas: {e}")
            return False, []
    
    def draw_detections(self, frame, detections):
        """Desenha as detecções no frame"""
        try:
            for detection in detections:
                x1, y1, x2, y2 = detection['bbox']
                confidence = detection['confidence']
                
                # Desenhar retângulo
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                # Adicionar texto com confiança
                label = f"Pessoa: {confidence:.2f}"
                cv2.putText(frame, label, (x1, y1-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            return frame
        except Exception as e:
            self.logger.error(f"Erro ao desenhar detecções: {e}")
            return frame
