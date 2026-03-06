# Titulo
# Caixa de texto
# A cada mensagem que o usuário enviar:
    # Mostrar a mensagem que o usuário enviou no chat
    # Pegar a pergunta e mandar para uma IA responder
    # Exibir a resposta da IA

# Frameworks de criação de chat do Python: Streamlit, Flask, Django, FastAPI
# Streamlit -> consegue criar o front e o back só com Python
# A IA que vamos usar: OpenAI
# Hugging Face -> se quiser criar meu proprio modelo
# py -m pip install streamlit openai
# py -m streamlit run main.py -> para rodar um arquivo  

import streamlit as st
from openai import OpenAI

modelo_ia = OpenAI(api_key="key-openai")

# Streamlit usa markdown - a # indica titulo
st.write("# Chatbot com IA")

if not "lista_mensagem" in st.session_state:# Verifica se já existe uma lista de mensagem criada na sessão atual
    st.session_state["lista_mensagem"] = []

for mensagem in st.session_state["lista_mensagem"]:
    st.chat_message(mensagem["role"]).write(mensagem["content"])

texto_usuario = st.chat_input("Digite sua mensagem")

if texto_usuario: # o if dessa forma indica, que se a variavel tiver algum valor, ele executa o if
    st.chat_message("user").write(texto_usuario) # tem como paramentro Nome (mostra a inicial do nome), user (mostra o icon de usuario), assistant (mostra o icon do robô)
    mensagem_usuario = {"role":"user", "content":texto_usuario}# cria um dicionario com o formato da mensagem
    st.session_state["lista_mensagem"].append(mensagem_usuario)# adiciona a mensagem na lista de mensagens


    resposta_ia = modelo_ia.chat.completions.create(
        messages=st.session_state["lista_mensagem"],
        model="gpt-4o-mini"
    )

    texto_resposta_ia = resposta_ia.choices[0].message.content

    st.chat_message("assistant").write(texto_resposta_ia)
    mensagem_ia = {"role":"assistant", "content": texto_resposta_ia}# cria um dicionario com o formato da mensagem
    st.session_state["lista_mensagem"].append(mensagem_ia)# adiciona a mensagem na lista de mensagens
