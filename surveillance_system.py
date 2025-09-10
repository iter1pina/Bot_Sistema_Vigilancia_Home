import asyncio
import logging
import time
from collections import deque
from datetime import datetime
import cv2
import threading
from camera_manager import CameraManager
from person_detector import PersonDetector
from telegram_bot import TelegramNotifier
from config import Config

class SurveillanceSystem:
    def __init__(self):
        self.camera = CameraManager()
        self.person_detector = PersonDetector()
        self.telegram = TelegramNotifier()
        self.logger = logging.getLogger(__name__)
        
        # Estado do sistema
        self.is_running = False
        self.last_alert_time = 0
        self.frame_buffer = deque(maxlen=Config.CAMERA_FPS * Config.VIDEO_CLIP_DURATION)
        
        # Threading
        self.main_thread = None
        self.recording_active = False
        
    async def initialize(self):
        """Inicializa todos os componentes do sistema"""
        self.logger.info("Inicializando sistema de vigilância...")
        
        # Testar conexão Telegram
        if not await self.telegram.test_connection():
            self.logger.error("Falha na conexão com Telegram")
            return False
        
        # Inicializar câmera
        if not self.camera.initialize_camera():
            self.logger.error("Falha na inicialização da câmera")
            return False
        
        self.logger.info("Sistema inicializado com sucesso!")
        return True
    
    def should_send_alert(self):
        """Verifica se deve enviar alerta baseado no cooldown"""
        current_time = time.time()
        return (current_time - self.last_alert_time) >= Config.ALERT_COOLDOWN
    
    async def process_detection(self, frame, person_detections):
        """Processa uma detecção de pessoa"""
        if not self.should_send_alert():
            return
        
        self.last_alert_time = time.time()
        
        try:
            # Desenhar detecções no frame
            annotated_frame = self.person_detector.draw_detections(frame.copy(), person_detections)
            
            # Salvar foto de alerta
            photo_path = self.camera.save_frame_as_photo(annotated_frame, "pessoa_detectada")
            
            # Criar clipe de vídeo dos últimos frames
            video_path = None
            if len(self.frame_buffer) > 0:
                video_path = self.camera.create_alert_clip(list(self.frame_buffer), "alerta_pessoa")
            
            # Enviar alertas via Telegram
            num_persons = len(person_detections)
            alert_message = f"Pessoa detectada na entrada da casa!\nNúmero de pessoas: {num_persons}"
            
            await self.telegram.send_alert_message(alert_message)
            
            if photo_path and Config.SEND_PHOTO:
                await self.telegram.send_photo(photo_path, "📸 Foto do alerta")
            
            if video_path and Config.SEND_VIDEO:
                await self.telegram.send_video(video_path, "🎥 Vídeo do alerta")
            
            self.logger.info(f"Alerta enviado: {num_persons} pessoa(s) detectada(s)")
            
        except Exception as e:
            self.logger.error(f"Erro ao processar detecção: {e}")
    
    async def main_loop(self):
        """Loop principal do sistema de vigilância"""
        self.logger.info("Iniciando monitoramento...")
        
        while self.is_running:
            try:
                # Capturar frame
                frame = self.camera.capture_frame()
                if frame is None:
                    await asyncio.sleep(0.1)
                    continue
                
                # Adicionar frame ao buffer
                self.frame_buffer.append(frame.copy())
                
                # Detectar movimento
                motion_detected, contours = self.camera.detect_motion(frame)
                
                # Se há movimento, verificar se há pessoas
                if motion_detected:
                    person_found, person_detections = self.person_detector.detect_persons(frame)
                    
                    if person_found:
                        await self.process_detection(frame, person_detections)
                        
                        # Iniciar gravação se não estiver gravando
                        if not self.recording_active:
                            self.start_continuous_recording()
                    
                    # Continuar gravação se estiver ativa
                    if self.recording_active:
                        self.camera.write_frame_to_video(frame)
                
                # Parar gravação se não há movimento por um tempo
                elif self.recording_active:
                    # Implementar lógica para parar gravação após período sem movimento
                    pass
                
                # Pequena pausa para não sobrecarregar o sistema
                await asyncio.sleep(0.03)  # ~30 FPS
                
            except Exception as e:
                self.logger.error(f"Erro no loop principal: {e}")
                await asyncio.sleep(1)
    
    def start_continuous_recording(self):
        """Inicia gravação contínua"""
        if not self.recording_active:
            recording_path = self.camera.start_recording("vigilancia")
            if recording_path:
                self.recording_active = True
                self.logger.info("Gravação contínua iniciada")
    
    def stop_continuous_recording(self):
        """Para gravação contínua"""
        if self.recording_active:
            self.camera.stop_recording()
            self.recording_active = False
            self.logger.info("Gravação contínua finalizada")
    
    async def start(self):
        """Inicia o sistema de vigilância"""
        if not await self.initialize():
            return False
        
        self.is_running = True
        
        # Iniciar gravação contínua
        self.start_continuous_recording()
        
        # Executar loop principal
        await self.main_loop()
        
        return True
    
    def stop(self):
        """Para o sistema de vigilância"""
        self.logger.info("Parando sistema de vigilância...")
        self.is_running = False
        
        # Parar gravação
        self.stop_continuous_recording()
        
        # Liberar recursos
        self.camera.release()
        
        self.logger.info("Sistema parado com sucesso")
    
    def cleanup_storage(self):
        """Limpa arquivos antigos"""
        self.camera.cleanup_old_recordings()
