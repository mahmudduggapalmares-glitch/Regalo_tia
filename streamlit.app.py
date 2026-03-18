import streamlit as st
import time

# Configuración de la página
st.set_page_config(page_title="Regalo para Tía Yasmin", page_icon="🎈")

# Estilos personalizados
st.markdown("""
    <style>
    .main {
        background-color: #fff9f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 25px;
        background-color: #ff6b6b;
        color: white;
        font-weight: bold;
    }
    .card {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        border-left: 8px solid #ff6b6b;
        margin-bottom: 20px;
    }
    .heart {
        color: #ff4b4b;
        font-size: 24px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- MÚSICA DE FONDO ---
# Usamos el video que proporcionaste como música instrumental inspiradora
st.video("https://youtu.be/SjX_2Ltx_IU")
st.caption("🎶 Dale Play al video de arriba para disfrutar de la música de fondo mientras juegas.")

# --- LÓGICA DEL JUEGO ---
if 'paso' not in st.session_state:
    st.session_state.paso = 0

def avanzar():
    st.session_state.paso += 1

# Título de la App
st.title("🎂 ¡Sorpresa Especial!")

if st.session_state.paso == 0:
    st.header("¡Hola, Tía Yasmin! ❤️")
    st.write("""
    Sé que tu cumpleaños ya pasó, pero no quería dejar pasar más tiempo sin entregarte tu regalo. 
    Lamento mucho la demora, ¡pero al fin está listo!
    
    Para ver lo que he preparado, primero debes demostrar qué tan buena eres con los acertijos.
    """)
    if st.button("¡Aceptar el desafío!"):
        avanzar()

elif st.session_state.paso == 1:
    st.subheader("🧩 Nivel 1: El Acertijo")
    st.write("**" "¿Qué tiene manos pero no puede aplaudir?" "**")
    respuesta1 = st.text_input("Escribe tu respuesta aquí:").lower().strip()
    
    if st.button("Verificar Respuesta"):
        if "reloj" in respuesta1:
            st.success("¡Excelente, Tía! ¡Adivinaste!")
            time.sleep(1)
            avanzar()
        else:
            st.error("¡Casi! Inténtalo de nuevo.")

elif st.session_state.paso == 2:
    st.subheader("🧩 Nivel 2: Uno más difícil...")
    st.write("**" "¿Qué sube pero nunca baja?" "**")
    respuesta2 = st.text_input("Pista: Todos la tenemos cada año...").lower().strip()
    
    if st.button("Confirmar"):
        if "edad" in respuesta2:
            st.balloons()
            st.success("¡Exacto! Ahora sí, llegaste a tu regalo.")
            time.sleep(1)
            avanzar()
        else:
            st.error("¡Piénsalo bien! Es algo que cambia cada cumpleaños.")

elif st.session_state.paso == 3:
    st.header("🎁 ¡Felicidades, Tía Yasmin! 🎁")
    st.subheader("Feliz Cumpleaños (con un poquito de retraso)")
    
    # Carta con Poema
    st.markdown("""
    <div class="card">
        <h3>📜 Una carta para ti</h3>
        <p><i>
        Entre flores y sonrisas, el tiempo se nos pasó,<br>
        pero el cariño que te tengo, nunca se retrasó.<br>
        Tía Yasmin querida, luz de nuestra familia,<br>
        que la vida te regale siempre una maravilla.
        </i></p>
        <p>Lamento que el regalo tardara en llegar, pero quería que fuera algo único que pudieras guardar. 
        Gracias por ser una persona tan especial en mi vida.</p>
    </div>
    """, unsafe_allow_html=True)

    # Sección de Halagos
    st.subheader("✨ Razones por las que eres la mejor:")
    col1, col2 = st.columns(2)
    with col1:
        st.write("🌟 **Tu alegría constante.**")
        st.write("💖 **Tu gran corazón.**")
    with col2:
        st.write("🎨 **Tu creatividad única.**")
        st.write("👩‍🍳 **¡Tus mejores consejos!**")

    st.write("---")
    st.markdown("### ❤️ **¡TE QUIERO MUCHÍSIMO!**")
    
    if st.button("Volver al inicio"):
        st.session_state.paso = 0

