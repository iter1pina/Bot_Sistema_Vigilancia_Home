# 🛠️ Guia de Instalação - Sistema de Vigilância

## Passo 1: Instalar Dependências

Execute os seguintes comandos **um por vez** no PowerShell:

```powershell
# Navegar para o diretório do projeto
cd C:\Users\LENOVO\Documents\sistema_vigilancia

# Instalar OpenCV (biblioteca de visão computacional)
pip install opencv-python

# Instalar NumPy (computação numérica)
pip install numpy

# Instalar bot do Telegram
pip install python-telegram-bot

# Instalar Pillow (processamento de imagens)
pip install Pillow

# Instalar python-dotenv (variáveis de ambiente)
pip install python-dotenv

# Instalar Ultralytics (YOLO para detecção de pessoas)
pip install ultralytics
```

## Passo 2: Testar Instalação

Após instalar cada dependência, execute:

```powershell
python simple_test.py
```

## Passo 3: Testar Câmera

```powershell
python test_camera.py
```

## Passo 4: Configurar Telegram Bot

1. **Criar Bot no Telegram:**
   - Abra o Telegram
   - Procure por `@BotFather`
   - Digite `/newbot`
   - Siga as instruções
   - Copie o **token** fornecido

2. **Obter Chat ID:**
   - Envie uma mensagem para seu bot
   - Acesse: `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates`
   - Procure por `"chat":{"id":` e copie o número

3. **Configurar arquivo .env:**
   - Copie `.env.example` para `.env`
   - Edite `.env` com seus dados:
   ```
   TELEGRAM_BOT_TOKEN=seu_token_aqui
   TELEGRAM_CHAT_ID=seu_chat_id_aqui
   ```

## Passo 5: Executar Sistema

```powershell
python main.py
```

## ⚠️ Problemas Comuns

### Erro "ModuleNotFoundError":
- Instale a biblioteca específica: `pip install nome_da_biblioteca`

### Erro de câmera:
- Verifique se a webcam está conectada
- Teste com outros aplicativos primeiro

### Erro de permissão:
- Execute PowerShell como Administrador

### Pip não encontrado:
- Reinstale Python com opção "Add to PATH"
