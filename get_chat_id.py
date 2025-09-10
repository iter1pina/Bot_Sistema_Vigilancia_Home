import asyncio
import sys
from telegram import Bot
from dotenv import load_dotenv
import os

load_dotenv()

async def get_chat_id():
    """Obtém o Chat ID do Telegram"""
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        print("❌ Token do bot não encontrado no arquivo .env")
        return
    
    try:
        bot = Bot(token=token)
        
        print("🤖 Buscando atualizações do bot...")
        print("📱 Envie uma mensagem qualquer para seu bot no Telegram agora!")
        print("⏳ Aguardando mensagem...")
        
        # Buscar atualizações
        updates = await bot.get_updates()
        
        if not updates:
            print("❌ Nenhuma mensagem encontrada.")
            print("💡 Certifique-se de:")
            print("   1. Enviar uma mensagem para seu bot no Telegram")
            print("   2. Executar este script novamente")
            return
        
        # Pegar a última mensagem
        last_update = updates[-1]
        chat_id = last_update.message.chat.id
        
        print(f"✅ Chat ID encontrado: {chat_id}")
        
        # Atualizar arquivo .env
        with open('.env', 'r') as f:
            content = f.read()
        
        # Substituir o chat_id
        content = content.replace('TELEGRAM_CHAT_ID=your_chat_id_here', f'TELEGRAM_CHAT_ID={chat_id}')
        
        with open('.env', 'w') as f:
            f.write(content)
        
        print("✅ Arquivo .env atualizado com sucesso!")
        
        # Testar enviando uma mensagem
        await bot.send_message(chat_id=chat_id, text="🎉 Configuração do bot concluída com sucesso!\n\n🏠 Sistema de vigilância pronto para uso!")
        print("✅ Mensagem de teste enviada!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        print("💡 Verifique se:")
        print("   1. O token está correto")
        print("   2. Você enviou uma mensagem para o bot")
        print("   3. Sua conexão com internet está funcionando")

if __name__ == "__main__":
    asyncio.run(get_chat_id())
