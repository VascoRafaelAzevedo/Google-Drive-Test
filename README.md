# Script de Concessão de Acesso ao Google Drive

Concede automaticamente permissões de leitura numa pasta do Google Drive a múltiplos utilizadores a partir de um ficheiro JSON.

---

## 1. Configuração da Google Cloud Console

### Criar Projeto

> Se quiserem fazer nova API key etc

1. Aceder a: https://console.cloud.google.com/
2. N seletor de projetos (topo) → **"Novo Projeto"**
3. Dar um nome (ex: `Script-Acesso`, nao pode ter nomes protegidos tipo drive ou gmail) 
4. Na barra de pesquisa procurar **"Google Drive API"**
5. Clique em **"Ativar"**

### Configurar Tela de Consentimento OAuth

1. Menu lateral (☰) → **"APIs e Serviços"** → **"Tela de Consentimento OAuth"**
2. Tipo de Usuário: **"Externo"** → **"Criar"**
3. Meter os campos obrigatórios:
   - Nome do Aplicativo
   - E-mail de Suporte
4. Na seção **"Scopes"**: ignorar
5. **O MAIS IMPORTANTE** - Na aba **"Público Alvo"**:
   - Descer até **"Utilizadores de Teste"**
   - Em **"+ ADICIONAR UTILIZADORES"**
   - Meter e-mail (o que se vai usar para fazer login)
   - Guardar

### Criar Credenciais OAuth

1. Menu lateral (☰) → **"APIs e Serviços"** → **"Credenciais"**
2. **"Criar Credenciais"** → **"ID do Cliente OAuth"**
3. Tipo de aplicativo: **"Aplicativo para computador"** (Desktop App)
4. Meter nome e → **"Criar"**
5. **"Fazer SEMPRE download do JSON"**
6. Renomear para `client_secret.json`
7. Meter na pasta deste repo, ou do projeto

---

## 🚀 2. Configuração do Projeto

Criar o virtual environment para o python e depois entrar.

### Instalar Dependências

```bash
pip install -r requirements.txt
```

### Configurar Variáveis de Ambiente

```bash
cp .env.example .env
```

Editar o `.env`:
- `FOLDER_ID`: ID da pasta do Google Drive (final do URL da pasta) EX: "https://drive.google.com/drive/u/0/folders/**1MRaniso4MxYiVWbhhXKKlC9v8exc38Er**"
- `JSON_FILE_NAME`: Nome do ficheiro JSON com users (ex: `users.json`)

### 2.3 Preparar Ficheiro JSON

O JSON deve conter uma lista com pelo menos o campo `personal_email`, se tiver com outro nome de campo, mudar no codigo:

```json
[
  {
    "name": "João Silva",
    "personal_email": "joao@example.com"
  }
]
```

---

## ▶️ 3. Executar

```bash
python3 adicionar_acesso_drive.py
```

**Primeira execução:**
1. Abre o navegador para autenticação
2. Faz login com o e-mail que adicionou como "Utilizador de Teste"
3. Aceita as permissões
4. Guarda credenciais em `token.pickle`
