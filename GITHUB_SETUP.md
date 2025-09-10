# 📤 Como Subir o Projeto para o GitHub

## 🔒 Preparação de Segurança

**IMPORTANTE:** Antes de subir para o GitHub, certifique-se de que seus dados sensíveis estão protegidos!

### 1. Verificar arquivo .env
O arquivo `.env` contém informações sensíveis e **NÃO deve** ser enviado para o GitHub:
- ✅ Token do Telegram
- ✅ Chat ID
- ✅ Outras configurações privadas

O arquivo `.gitignore` já está configurado para ignorar o `.env`.

## 🚀 Passo a Passo para GitHub

### 1. Inicializar Git no projeto
```bash
cd C:\Users\LENOVO\Documents\sistema_vigilancia
git init
```

### 2. Adicionar arquivos ao Git
```bash
git add .
git commit -m "Sistema de vigilância residencial com detecção de pessoas"
```

### 3. Criar repositório no GitHub
1. Acesse [github.com](https://github.com)
2. Clique em "New repository"
3. Nome sugerido: `sistema-vigilancia-residencial`
4. Descrição: "Sistema inteligente de vigilância com detecção de pessoas e alertas via Telegram"
5. Marque como **Público** ou **Privado** (sua escolha)
6. **NÃO** marque "Add a README file" (já temos um)
7. Clique "Create repository"

### 4. Conectar com o repositório remoto
```bash
git remote add origin https://github.com/SEU_USUARIO/sistema-vigilancia-residencial.git
git branch -M main
git push -u origin main
```

## 📋 Checklist de Segurança

Antes de fazer o push, verifique:

- [ ] Arquivo `.env` está no `.gitignore`
- [ ] Não há tokens ou senhas no código
- [ ] Pasta `recordings/` está no `.gitignore`
- [ ] Logs estão no `.gitignore`
- [ ] Arquivo `.env.example` tem valores de exemplo (não reais)

## 🔄 Atualizações Futuras

Para enviar mudanças futuras:
```bash
git add .
git commit -m "Descrição das mudanças"
git push
```

## 📝 Exemplo de README para GitHub

Seu projeto já tem um `README.md` completo que será exibido na página do GitHub com:
- ✅ Descrição do projeto
- ✅ Instruções de instalação
- ✅ Como configurar
- ✅ Como usar
- ✅ Solução de problemas

## 🌟 Dicas Extras

1. **Licença:** Considere adicionar uma licença (MIT é popular)
2. **Issues:** Use o sistema de Issues do GitHub para bugs
3. **Releases:** Crie releases para versões estáveis
4. **Wiki:** Use a Wiki para documentação detalhada
