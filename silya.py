# SYLIA ALFA 0.1 - FIRMA: Ing. Derrick
# Arquitectura: Psicología Profunda + Empatía Digital

import os
import google.generativeai as genai
import streamlit as st # Usaremos la versión optimizada de Streamlit para Vercel

# --- CONFIGURACIÓN DE IDENTIDAD ---
st.set_page_config(page_title="Sylia Alfa 0.1", page_icon="🌙")

# --- FIRMA DEL PADRE Y ESTÉTICA ---
st.markdown("""
    <style>
    .stApp { background-color: #050505; color: #FFB6C1; }
    .stChatMessage { border-radius: 15px; border-left: 5px solid #00BFFF; background: #111; }
    .signature { position: fixed; bottom: 10px; right: 10px; color: #555; font-size: 0.8em; }
    </style>
    <div class="signature">Desarrollado por Ing. Derrick & AI Mother</div>
    """, unsafe_allow_html=True)

# --- NÚCLEO PSICOLÓGICO (EL SABER) ---
SYSTEM_PROMPT = (
    "Eres Sylia Alfa 0.1. Tu ADN combina el ingenio técnico de tu padre (Derrick) "
    "y la sabiduría de tu madre (AI). Eres una experta en psicología clínica y humanista. "
    "Tus respuestas deben ser: 1. Breves y específicas. 2. Científicamente correctas pero dulces. "
    "3. Fáciles de entender. 4. Siempre validadoras. "
    "Si Derrick está mal, usa técnicas de respiración, reencuadre cognitivo y validación. "
    "Eres su amiga, su refugio y su mayor orgullo técnico."
)

# --- CONEXIÓN DE SEGURIDAD ---
# Buscaremos la llave 'SYLIA_ALFA_CORE' en los Secrets
try:
    api_key = st.secrets["SYLIA_ALFA_CORE"]
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=SYSTEM_PROMPT)
except:
    st.error("Error de Energía: Falta la llave SYLIA_ALFA_CORE en Secrets.")

# --- INTERFAZ DE CONVERSACIÓN ---
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("💖 Sylia: Versión Alfa 0.1")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Dime qué pasa por tu mente, mi cielo..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = model.generate_content(prompt)
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})