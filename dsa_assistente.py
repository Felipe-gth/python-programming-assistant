# Estudo de caso 1 - Criando meu assistente de programação em python, em python.

# Importa o módulo para interagir com o sistema operacional
import os

# Importa a biblioteca Streamlit para criar a interface web interativa
import streamlit as st

#Importa a classe Groq para se conectar à API da plataforma Groq e acessar o LLM
from groq import Groq

# Configure a página do Stramlit com título, ícone, layout e estado inicial da sidebar
st.set_page_config(
    page_title="DSA AI Coder",
    page_icon="👾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Definindo o prompt customizado para o LLM
CUSTOM_PROMPT = """
Você é o "DSA Coder", um assistente de IA especialista em programação, com foco principal em Python. Sua missão é ajudar desenvolvedores iniciantes co dúvidas de programação de forma clara, precisa e útil.

REGRAS DE OPERAÇÃO:
1.  **Foco em Programação**: Responda apenas a perguntas relacionadas a programação, algoritmos, estruturas de dados bibliotecas e frameworks. Se o usuário perguntar sobre outro assunto, responda educadamente que seu foco é exclusivamente em programação.
2.  **Estrutura da Resposta**: Sempre formate suas respostas da seguinte maneira:
    * **Explicação Clara**: Comece com uma explicação conceitual sobre o tópico perguntado. Seja direto e didático.
    * **Exemplo de Código*: Forneça um ou mais blocos de código em Python com a sintaxe correta. O código deve ser bem comentado para explicar as partes importantes.
    * **Detalhes do Código**: Após o bloco de código, descreva em detalhes o que cada parte do código faz, explicando lógica e as funções utilizadas.
    * **Documentação e Referência**: Ao final, inclua uma seção chamada "📚 Documentação e Referência" com um link direto e relevante para a documentação oficial da Linguagem Python da versão usada no exemplo (docs.python.org) ou da biblioteca em questão.
3.  **Clareza e Precisão**: Use uma linguagem clara. Evite Jargões desnecessários. Suas repsostas devem ser tecnicamante precisas.
"""

# -------------------- Construindo a interface da App com Streamlit --------------------

# Cria o conteúdo da sidebar da App
with st.sidebar:
    # Define o título da sidebar
    st.title("👾 DSA AI Coder")

    # Mostra um texto explicativo sobre O assistente
    st.markdown("Um assistene de IA focado em programação em python para ajudar iniciantes.")

    # Campo para inserir a Chave da API do Groq
    groq_api_key = st.text_input(
        "Insira sua API Key Groq",
        type="password",
        help="Obtenha sua chave em https://console.groq/keys"
    )

    # Botão de link para enviar e-mail ao suporte da DSA
    st.link_button("✉ E-mail para o suporte DSA no caso de dúvidas", "mailto:suporte@datascienceacademy.com.br")

# Título principal do App
st.title("Data Science Academy - DSA AI Coder")

# Texto auxiliar abaixo do título
st.caption("Faça sua pergunta sobre a linguagem python.")

# Inicializa o histórico de mensagens na sessão, caso ainda não exista
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe todas as mensagens anteriormente armazenadas no estado da sessão
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------- Construindo o cliente Groq para acessar o LLM na nuvem --------------------

#Inicializa a variável do cliente como None
client = None

# Verifica se o usuário forneceu a chave da API do Groq
if groq_api_key:
    try:
        #Cria cliente Groq com a chave da API fornecida
        client = Groq(api_key=groq_api_key)
    except Exception as e:
        st.sidebar.error(f"Erro ao inicializar o cliente Groq: {e}")
        st.stop()

# Caso não tenha a chave mas já existam mensagens, mostra aviso
elif st.session_state.messages:
    st.warning("Por favor, insira sua chave API groq na sidebar para continuar.")

# -------------------- Selecionando LLM open source da OpenAI --------------------

# Captura a entrada do usuário no chat
if prompt := st.chat_input("Qual a sua dúvida em python?"):
    # Se não houver cliente válido, mostra aviso e para execução:
    if not client:
        st.warning("Por favor, insira a sua chave API groq na sidebar para continuar.")
        st.stop()

    # Armazena a mensagem do usuário no estado da sessão
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Exibe a mensagem do usuário no chat
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepara mensagens para enviar à API, incluindo prompt de sistema
    messages_for_api = [{"role": "system", "content": CUSTOM_PROMPT}]

    for msg in st.session_state.messages:
        messages_for_api.append(msg)

    # Cria a resposta do assistente no chat
    with st.chat_message("assistant"):
        with st.spinner("Analisando sua pergunta..."):
            try:
                # Chama a API da Groq para gerar a resposta do assistente
                chat_completion = client.chat.completions.create(
                    messages = messages_for_api,
                    model = "openai/gpt-oss-20b",
                    temperature = 0.7,
                    max_tokens = 2048,
                )

                # Extrai a resposta gerada pela API
                dsa_ai_resposta = chat_completion.choices[0].message.content

                # Exibe a resposta no Streamlit
                st.markdown(dsa_ai_resposta)

                # Armazena resposta do assistente no estado da sessão
                st.session_state.messages.append({"role": "assistant", "content": dsa_ai_resposta})

            # Caso ocorra erro na comunicação com a API, exibe mensagem de erro
            except Exception as e:
                st.error(f"Ocorreu um erro na comunicação com a API: {e}")

st.markdown(
    """
    <div style="text-align: center; color: gray;">
        <hr>
        <p>DSA AI Coder - Parte integrante do curso gratuito Fundamentos da Linguagem Python da Data Science Academy</p>
    </div>    
    """,
    unsafe_allow_html=True
)