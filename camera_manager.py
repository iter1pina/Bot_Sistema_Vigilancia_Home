import cv2
import numpy as np
import logging
import os
from datetime import datetime
from config import Config
import threading
import time

class CameraManager:
    def __init__(self):
        self.cap = None
        self.is_recording = False
        self.video_writer = None
        self.logger = logging.getLogger(__name__)
        self.background_subtractor = cv2.createBackgroundSubtractorMOG2(detectShadows=True)
        self.recording_thread = None
        
        # Ensure storage directory exists
        if not os.path.exists(Config.STORAGE_PATH):
            os.makedirs(Config.STORAGE_PATH)
    
    def initialize_camera(self):
        """Inicializa a câmera"""
        try:
            self.cap = cv2.VideoCapture(Config.CAMERA_INDEX)
            if not self.cap.isOpened():
                raise Exception("Não foi possível abrir a câmera")
            
            # Configurar resolução e FPS
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, Config.CAMERA_WIDTH)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, Config.CAMERA_HEIGHT)
            self.cap.set(cv2.CAP_PROP_FPS, Config.CAMERA_FPS)
            
            self.logger.info("Câmera inicializada com sucesso")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao inicializar câmera: {e}")
            return False
    
    def capture_frame(self):
        """Captura um frame da câmera"""
        if self.cap is None or not self.cap.isOpened():
            return None
        
        ret, frame = self.cap.read()
        if ret:
            return frame
        return None
    
    def detect_motion(self, frame):
        """Detecta movimento no frame"""
        try:
            # Aplicar background subtraction
            fg_mask = self.background_subtractor.apply(frame)
            
            # Remover ruído
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
            fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)
            
            # Encontrar contornos
            contours, _ = cv2.findContours(fg_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            # Verificar se há movimento significativo
            for contour in contours:
                area = cv2.contourArea(contour)
                if area > Config.MOTION_THRESHOLD:
                    return True, contours
            
            return False, []
        except Exception as e:
            self.logger.error(f"Erro na detecção de movimento: {e}")
            return False, []
    
    def save_frame_as_photo(self, frame, prefix="alert"):
        """Salva um frame como foto"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{prefix}_{timestamp}.jpg"
            filepath = os.path.join(Config.STORAGE_PATH, filename)
            
            cv2.imwrite(filepath, frame)
            self.logger.info(f"Foto salva: {filepath}")
            return filepath
        except Exception as e:
            self.logger.error(f"Erro ao salvar foto: {e}")
            return None
    
    def start_recording(self, prefix="recording"):
        """Inicia gravação de vídeo"""
        if self.is_recording:
            return None
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{prefix}_{timestamp}{Config.VIDEO_EXTENSION}"
            filepath = os.path.join(Config.STORAGE_PATH, filename)
            
            fourcc = cv2.VideoWriter_fourcc(*Config.VIDEO_CODEC)
            self.video_writer = cv2.VideoWriter(
                filepath, fourcc, Config.CAMERA_FPS,
                (Config.CAMERA_WIDTH, Config.CAMERA_HEIGHT)
            )
            
            self.is_recording = True
            self.current_recording_path = filepath
            self.logger.info(f"Gravação iniciada: {filepath}")
            return filepath
        except Exception as e:
            self.logger.error(f"Erro ao iniciar gravação: {e}")
            return None
    
    def write_frame_to_video(self, frame):
        """Escreve um frame no vídeo em gravação"""
        if self.is_recording and self.video_writer is not None:
            self.video_writer.write(frame)
    
    def stop_recording(self):
        """Para a gravação de vídeo"""
        if self.is_recording and self.video_writer is not None:
            self.video_writer.release()
            self.video_writer = None
            self.is_recording = False
            self.logger.info("Gravação finalizada")
            return self.current_recording_path
        return None
    
    def create_alert_clip(self, frames, prefix="alert_clip"):
        """Cria um clipe de vídeo curto para alerta"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{prefix}_{timestamp}{Config.VIDEO_EXTENSION}"
            filepath = os.path.join(Config.STORAGE_PATH, filename)
            
            fourcc = cv2.VideoWriter_fourcc(*Config.VIDEO_CODEC)
            clip_writer = cv2.VideoWriter(
                filepath, fourcc, Config.CAMERA_FPS,
                (Config.CAMERA_WIDTH, Config.CAMERA_HEIGHT)
            )
            
            for frame in frames:
                clip_writer.write(frame)
            
            clip_writer.release()
            self.logger.info(f"Clipe de alerta criado: {filepath}")
            return filepath
        except Exception as e:
            self.logger.error(f"Erro ao criar clipe de alerta: {e}")
            return None
    
    def cleanup_old_recordings(self):
        """Remove gravações antigas baseado na configuração"""
        try:
            current_time = time.time()
            max_age = Config.MAX_STORAGE_DAYS * 24 * 3600  # Convert days to seconds
            
            for filename in os.listdir(Config.STORAGE_PATH):
                filepath = os.path.join(Config.STORAGE_PATH, filename)
                if os.path.isfile(filepath):
                    file_age = current_time - os.path.getmtime(filepath)
                    if file_age > max_age:
                        os.remove(filepath)
                        self.logger.info(f"Arquivo antigo removido: {filename}")
        except Exception as e:
            self.logger.error(f"Erro na limpeza de arquivos: {e}")
    
    def release(self):
        """Libera recursos da câmera"""
        if self.cap is not None:
            self.cap.release()
        if self.video_writer is not None:
            self.video_writer.release()
        cv2.destroyAllWindows()
        self.logger.info("Recursos da câmera liberados")
