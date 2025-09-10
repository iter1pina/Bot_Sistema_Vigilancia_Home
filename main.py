import asyncio
import logging
import signal
import sys
from surveillance_system import SurveillanceSystem

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('surveillance.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

class SurveillanceApp:
    def __init__(self):
        self.system = SurveillanceSystem()
        self.logger = logging.getLogger(__name__)
        
    async def run(self):
        """Executa o sistema de vigilância"""
        try:
            self.logger.info("=== SISTEMA DE VIGILÂNCIA INICIADO ===")
            await self.system.start()
        except KeyboardInterrupt:
            self.logger.info("Interrupção pelo usuário")
        except Exception as e:
            self.logger.error(f"Erro crítico: {e}")
        finally:
            self.system.stop()
            self.logger.info("=== SISTEMA DE VIGILÂNCIA FINALIZADO ===")
    
    def signal_handler(self, signum, frame):
        """Manipula sinais do sistema para parada segura"""
        self.logger.info("Sinal de parada recebido")
        self.system.stop()
        sys.exit(0)

async def main():
    app = SurveillanceApp()
    
    # Configurar manipuladores de sinal para parada segura
    signal.signal(signal.SIGINT, app.signal_handler)
    signal.signal(signal.SIGTERM, app.signal_handler)
    
    await app.run()

if __name__ == "__main__":
    asyncio.run(main())
