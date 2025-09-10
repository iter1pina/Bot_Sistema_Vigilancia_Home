# Sistema de Vigilância Residencial 🏠🔒

Sistema inteligente de vigilância que monitora a entrada da sua casa usando webcam, detecta pessoas e envia alertas via Telegram com fotos e vídeos.

## 🚀 Funcionalidades

- **Detecção de Pessoas**: Usa IA (YOLO) para detectar pessoas na entrada
- **Alertas via Telegram**: Envia fotos e vídeos automaticamente
- **Gravação Contínua**: Salva vídeos no HD do PC
- **Detecção de Movimento**: Sistema inteligente de detecção
- **Armazenamento Automático**: Organiza e limpa arquivos antigos
- **Configuração Flexível**: Fácil personalização via arquivo de configuração

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Webcam conectada ao PC
- Conta no Telegram
- Bot do Telegram configurado

## 🛠️ Instalação

### 1. Clone ou baixe o projeto
```bash
cd C:\Users\LENOVO\Documents\sistema_vigilancia
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure o Bot do Telegram

#### Criar Bot no Telegram:
1. Abra o Telegram e procure por `@BotFather`
2. Digite `/newbot` e siga as instruções
3. Escolha um nome e username para seu bot
4. Copie o **token** fornecido

#### Obter Chat ID:
1. Envie uma mensagem qualquer para seu bot
2. Acesse no navegador: `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates`
3. Procure por `"chat":{"id":` e copie o número

### 4. Configurar variáveis de ambiente
1. Copie o arquivo `.env.example` para `.env`
2. Edite o arquivo `.env` com seus dados:
```
TELEGRAM_BOT_TOKEN=seu_token_aqui
TELEGRAM_CHAT_ID=seu_chat_id_aqui
```

## 🎯 Como Usar

### Executar o sistema:
```bash
python main.py
```

### Parar o sistema:
- Pressione `Ctrl+C` no terminal
- O sistema irá parar de forma segura

## ⚙️ Configurações

Edite o arquivo `config.py` para personalizar:

- **Câmera**: Resolução, FPS, índice da câmera
- **Detecção**: Sensibilidade de movimento e confiança de pessoa
- **Alertas**: Intervalo entre alertas, tipos de mídia
- **Armazenamento**: Duração de retenção dos vídeos

## 📁 Estrutura de Arquivos

```
sistema_vigilancia/
├── main.py                 # Arquivo principal
├── surveillance_system.py  # Sistema principal de vigilância
├── camera_manager.py       # Gerenciamento da câmera
├── person_detector.py      # Detecção de pessoas (IA)
├── telegram_bot.py         # Integração com Telegram
├── config.py              # Configurações do sistema
├── requirements.txt       # Dependências Python
├── .env                   # Variáveis de ambiente (criar)
├── .env.example          # Exemplo de configuração
├── recordings/           # Pasta para vídeos (criada automaticamente)
└── surveillance.log      # Log do sistema
```

## 🔧 Solução de Problemas

### Erro de câmera:
- Verifique se a webcam está conectada
- Teste com outros aplicativos (ex: Camera do Windows)
- Altere `CAMERA_INDEX` no `config.py` (tente 0, 1, 2...)

### Erro do Telegram:
- Verifique se o token está correto no arquivo `.env`
- Confirme se o Chat ID está correto
- Teste enviando mensagem manual para o bot

### Erro de dependências:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Performance lenta:
- Reduza a resolução da câmera no `config.py`
- Ajuste o `MOTION_THRESHOLD` para valor maior
- Feche outros programas que usam a câmera

## 📊 Logs e Monitoramento

- Logs são salvos em `surveillance.log`
- Acompanhe o status no terminal
- Verifique mensagens de erro nos logs

## 🔒 Segurança

- Mantenha o arquivo `.env` seguro (não compartilhe)
- Use um bot dedicado apenas para este sistema
- Configure o Chat ID apenas para você

## 🆘 Suporte

Se encontrar problemas:
1. Verifique os logs em `surveillance.log`
2. Confirme se todas as dependências estão instaladas
3. Teste a câmera e conexão Telegram separadamente

## 📝 Notas Importantes

- O sistema detecta apenas pessoas (não animais ou objetos)
- Funciona melhor com boa iluminação
- Requer conexão com internet para Telegram
- Vídeos são salvos localmente no PC
