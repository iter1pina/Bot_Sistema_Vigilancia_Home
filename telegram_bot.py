import asyncio
import logging
from telegram import Bot
from telegram.error import TelegramError
from config import Config
import os
from datetime import datetime

class TelegramNotifier:
    def __init__(self):
        self.bot = Bot(token=Config.TELEGRAM_BOT_TOKEN)
        self.chat_id = Config.TELEGRAM_CHAT_ID
        self.logger = logging.getLogger(__name__)
        
    async def send_photo(self, photo_path, caption=""):
        """Envia uma foto via Telegram"""
        try:
            with open(photo_path, 'rb') as photo:
                await self.bot.send_photo(
                    chat_id=self.chat_id,
                    photo=photo,
                    caption=caption
                )
            self.logger.info(f"Foto enviada: {photo_path}")
            return True
        except TelegramError as e:
            self.logger.error(f"Erro ao enviar foto: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Erro inesperado ao enviar foto: {e}")
            return False
    
    async def send_video(self, video_path, caption=""):
        """Envia um vídeo via Telegram"""
        try:
            with open(video_path, 'rb') as video:
                await self.bot.send_video(
                    chat_id=self.chat_id,
                    video=video,
                    caption=caption
                )
            self.logger.info(f"Vídeo enviado: {video_path}")
            return True
        except TelegramError as e:
            self.logger.error(f"Erro ao enviar vídeo: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Erro inesperado ao enviar vídeo: {e}")
            return False
    
    async def send_alert_message(self, message):
        """Envia uma mensagem de alerta"""
        try:
            timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            full_message = f"🚨 ALERTA DE SEGURANÇA 🚨\n\n{message}\n\nHorário: {timestamp}"
            
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=full_message
            )
            self.logger.info("Mensagem de alerta enviada")
            return True
        except TelegramError as e:
            self.logger.error(f"Erro ao enviar mensagem: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Erro inesperado ao enviar mensagem: {e}")
            return False
    
    async def test_connection(self):
        """Testa a conexão com o Telegram"""
        try:
            await self.bot.get_me()
            await self.send_alert_message("Sistema de vigilância iniciado com sucesso! 🏠✅")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao testar conexão: {e}")
            return False
