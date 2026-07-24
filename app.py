import os
from google import genai

# Inicializa o cliente do Gemini puxando a chave salva no sistema de forma segura
client = genai.Client()

# 1. Nossa ferramenta (Tool) que simula o salvamento no banco de dados
def salvar_lead(nome: str, email: str, servico_interesse: str) -> str:
    """
    Anota e salva os dados de contato de um cliente em potencial (lead).

    Args:
        nome: O nome completo do cliente.
        email: O endereço de e-mail de contato do cliente.
        servico_interesse: O serviço ou produto pelo qual o cliente demonstrou interesse.
    """
    print(f"\n[SISTEMA]: Chamando banco de dados...")
    print(f"[SISTEMA]: Dados salvos -> Nome: {nome} | E-mail: {email} | Interesse: {servico_interesse}")
    return f"Sucesso: O lead {nome} foi salvo no sistema com interesse em '{servico_interesse}'."

# 2. Criamos o chat enviando as instruções de comportamento e a ferramenta
chat = client.chats.create(
    model="gemini-2.5-flash",
    config={
        "system_instruction": "Você é um assistente de triagem simpático. Seu objetivo é descobrir o nome, e-mail e serviço de interesse do cliente. Assim que coletar essas TRÊS informações, use a ferramenta salvar_lead imediatamente. Não invente dados.",
        "tools": [salvar_lead]
    }
)

print("\n==================================================")
print("   AGENTE DE TRIAGEM GEMINI - CHAT INICIADO       ")
print("   (Digite 'sair' para encerrar a conversa)       ")
print("==================================================\n")

# 3. Loop contínuo para manter o chat rodando no terminal
while True:
    texto_usuario = input("Você: ")
    
    if texto_usuario.lower() == 'sair':
        print("\nAtendimento encerrado. Até logo!")
        break
        
    # Envia a mensagem do usuário para o chat
    response = chat.send_message(texto_usuario)
    
    # Exibe a resposta que o Gemini gerou para o usuário
    print(f"Gemini: {response.text}\n")
