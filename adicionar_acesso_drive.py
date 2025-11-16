import json
import os
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
from dotenv import load_dotenv # type: ignore

# --- 1. CARREGAR CONFIGURAÇÕES DO FICHEIRO .env ---
load_dotenv()

FOLDER_ID = os.getenv('FOLDER_ID')

JSON_FILE_NAME = os.getenv('JSON_FILE_NAME', 'users.json')

SCOPES = ['https://www.googleapis.com/auth/drive']
# -----------------------------------------------------------


def extract_emails(caminho_json):
    """Carrega o JSON e retorna uma lista de e-mails únicos."""
    try:
        with open(caminho_json, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        
        # IMPORTANTE: Adapte esta linha à estrutura do seu JSON.
        # Este exemplo assume que o JSON é uma lista [ ] de dicionários { }
        # e que cada dicionário tem uma chave 'email'.
        lista_emails = []
        if isinstance(dados, list):
            for item in dados:
                if isinstance(item, dict) and 'personal_email' in item:
                    lista_emails.append(item['personal_email'])
        else:
            # Adapte aqui se o seu JSON tiver outra estrutura
            print("Estrutura JSON não esperada. Adapte o código 'extrair_emails'.")

        return list(set(lista_emails)) # 'set()' remove e-mails duplicados

    except FileNotFoundError:
        print(f"❌ ERRO CRÍTICO: Ficheiro JSON '{caminho_json}' não encontrado.")
        return None
    except Exception as e:
        print(f"❌ ERRO CRÍTICO: Falha ao ler ou processar o JSON: {e}")
        return None

def conceder_acesso_drive(lista_emails, folder_id):
    creds = None
    
    # 1. AUTENTICAÇÃO
    # O ficheiro 'token.pickle' guarda login.
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
            
    # Se não houver credenciais válidas, pede ao utilizador para fazer login.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Usa o 'client_secret.json' para iniciar login com oauth2
            flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', SCOPES)
            print("Autentica-te no browser...")
            creds = flow.run_local_server(port=0)
            
        # Salva as credenciais para a próxima vez
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    print("\n✅Autenticação bem-sucedida.")
    
    # 2. API
    drive_service = build('drive', 'v3', credentials=creds)

    print(f"\ A dar acesso à pasta (ID: {folder_id}) para {len(lista_emails)} e-mails...")

    # 3. CONCEDER PERMISSÕES (LOOP)
    for email in lista_emails:
        try:
            permission_body = {
                'type': 'user',
                'role': 'reader', # Alterar para 'writer' se for para editar
                'emailAddress': email
            }

            # pedido à API
            drive_service.permissions().create(
                fileId=folder_id,
                body=permission_body,
                sendNotificationEmail=True, # Envia um e-mail de notificação
                fields='id'
            ).execute()
            
            print(f" ✅ Sucesso: {email}")

        except Exception as e:
            print(f" ❌ Erro ao conceder acesso a {email}: {e}")

# --- EXECUÇÃO PRINCIPAL ---
if __name__ == '__main__':
    # Validar se as variáveis de ambiente foram carregadas
    if not FOLDER_ID:
        print("❌ ERRO: FOLDER_ID não está definido no ficheiro .env")
        print("Por favor, cria um ficheiro .env baseado no .env.example e preenche o FOLDER_ID")
        exit(1)
    
    EMAILS_PARA_ADICIONAR = extract_emails(JSON_FILE_NAME)
    
    if EMAILS_PARA_ADICIONAR is not None:
        if EMAILS_PARA_ADICIONAR:
            conceder_acesso_drive(EMAILS_PARA_ADICIONAR, FOLDER_ID)
            print("\nFIM.")
        else:
            print("\nNenhum e-mail encontrado no ficheiro JSON.")
    else:
        print("\nO script não correu por causa de erros.")