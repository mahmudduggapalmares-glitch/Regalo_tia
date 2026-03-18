import streamlit as st
import time

# Configuración de la página
st.set_page_config(page_title="Regalo para Tía Yasmin", page_icon="🎂")

# Estilos personalizados para que se vea más bonito
st.markdown("""
    <style>
    .main {
        background-color: #fdf2f2;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
    }
    .poem-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #ff4b4b;
        font-style: italic;
    }
    </style>
    """, unsafe_allow_html=True)

# Título Principal
st.title("🎁 Una sorpresa para Tía Yasmin")

# --- MÚSICA DE FONDO ---
st.write("🎵 *Dale play para acompañar la lectura:*")
try:
    audio_file = open('piano.mp3', 'rb')
    audio_bytes = audio_file.read()
    st.audio(audio_bytes, format='audio/mp3')
except FileNotFoundError:
    st.info("Nota: Sube un archivo llamado 'piano.mp3' a GitHub para escuchar la música.")

# --- INICIO DEL JUEGO ---
if 'paso' not in st.session_state:
    st.session_state.paso = 0

def siguiente_paso():
    st.session_state.paso += 1

# Lógica del Juego/Página
if st.session_state.paso == 0:
    st.header("¡Hola, Tía!")
    st.write("""
    Sé que mi regalo llega un poquito tarde... lamento mucho la demora, 
    pero al fin pude terminarlo y quería que fuera algo especial hecho por mí.
    
    Para ver tu regalo, primero debes superar unos pequeños acertijos. ¿Lista?
    """)
    if st.button("¡Empezar el desafío!"):
        siguiente_paso()

elif st.session_state.paso == 1:
    st.subheader("🧩 Acertijo 1")
    st.write("Vuelo sin alas, lloro sin ojos. ¿Qué soy?")
    respuesta = st.text_input("Tu respuesta (una palabra):").lower().strip()
    if st.button("Verificar"):
        if "nube" in respuesta:
            st.success("¡Correcto!")
            time.sleep(1)
            siguiente_paso()
        else:
            st.error("Inténtalo de nuevo, tía. ¡Tú puedes!")

elif st.session_state.paso == 2:
    st.subheader("🧩 Acertijo 2")
    st.write("Tiene dientes y no muerde, desenreda lo que pierde. ¿Qué es?")
    respuesta = st.text_input("Tu respuesta:").lower().strip()
    if st.button("Verificar"):
        if "peine" in respuesta:
            st.success("¡Exacto! Casi llegamos...")
            time.sleep(1)
            siguiente_paso()
        else:
            st.error("¡Cerca! Pero no es esa.")

elif st.session_state.paso == 3:
    st.balloons()
    st.header("🎂 ¡Feliz Cumpleaños Atrasado! 🎂")
    
    st.markdown("""
    <div class="poem-box">
    <b>Querida Tía Yasmin:</b><br><br>
    Perdón por la tardanza, el tiempo se me escapó,<br>
    pero este detalle con mucho cariño se preparó.<br>
    Eres una mujer increíble, llena de luz y bondad,<br>
    mereces todo lo bueno por toda la eternidad.<br><br>
    Gracias por tu paciencia y por ser como eres,<br>
    en mi lista de personas favoritas, ¡tú siempre tienes los mejores niveles!
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📜 Una Carta para ti")
        st.write("""
        Tía, quería decirte que te admiro mucho. Tu alegría y tu forma de ser 
        hacen que la familia sea mejor. Lamento que el regalo haya tardado, 
        pero quería aprender a programar esto solo para ti.
        """)
        
    with col2:
        st.subheader("✨ Tus Halagos")
        st.write("✅ La más detallista")
        st.write("✅ Corazón de oro")
        st.write("✅ Siempre elegante")
        st.write("✅ ¡La mejor tía del mundo!")

    st.markdown("### ❤️ **¡TE QUIERO MUCHO!**")
    
    if st.button("Reiniciar"):
        st.session_state.paso = 0

