import streamlit as st
import random

# Configuración de la página
st.set_page_config(page_title="💖 Solo Corazones para ti AMOR 💖", page_icon="❤️", layout="centered")

# --- CÓDIGO HTML/CSS PARA EL CORAZÓN QUE LATE CENTRAL ---
corazon_latiendo_html = """
<style>
.contenedor-corazon {
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: -20px;
}
.corazon {
    font-size: 100px;
    color: #ff1493;
    animation: latido 1s infinite;
    transform-origin: center;
}
@keyframes latido {
    0% { transform: scale(1); }
    15% { transform: scale(1.1); }
    30% { transform: scale(1); }
    45% { transform: scale(1.15); }
    60% { transform: scale(1); }
    100% { transform: scale(1); }
}
</style>
<div class="contenedor-corazon">
    <div class="corazon">❤️</div>
</div>
"""

# --- FUNCIÓN PARA LLENAR LA PANTALLA DE CORAZONES ---
def generar_lluvia_corazones():
    css = """
    <style>
    .lluvia-corazones {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        pointer-events: none; /* Para que no interfieran con los botones */
        z-index: 9999;
        overflow: hidden;
    }
    .corazon-cayendo {
        position: absolute;
        top: -10vh;
        animation-name: caer;
        animation-timing-function: linear;
        animation-iteration-count: infinite; /* Caen sin parar */
    }
    @keyframes caer {
        0% { transform: translateY(0) rotate(0deg); opacity: 1; }
        100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
    }
    </style>
    <div class="lluvia-corazones">
    """
    html = css
    # Generamos 100 corazones con tamaños, posiciones y velocidades al azar
    for _ in range(100):
        left = random.randint(0, 100)
        duracion = random.uniform(3, 8)  
        retraso = random.uniform(0, 5)   
        tamano = random.randint(20, 60)  
        
        html += f"<div class='corazon-cayendo' style='left: {left}vw; animation-duration: {duracion}s; animation-delay: {retraso}s; font-size: {tamano}px;'>❤️</div>"
    
    html += "</div>"
    return html

# ==========================================
# --- INTERFAZ VISUAL DE LA APP ---
# ==========================================

# Título y pregunta principal (Centrados con HTML)
st.markdown("<h1 style='text-align: center; color: white;'>Tengo una pregunta muy importante... 🫣</h1>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Mostramos el corazón latiendo gigante en el centro
st.markdown(corazon_latiendo_html, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<h2 style='text-align: center; color: white;'>¿Me amas?</h2>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Creamos dos columnas para los botones
col1, col2 = st.columns(2)

with col1:
    boton_si = st.button("Sí 🥰 ¡Te amo!", use_container_width=True, type="primary")

with col2:
    boton_no = st.button("No (Mentira 😤)", use_container_width=True)

# Lógica de los botones
if boton_si:
    # 1. ¡Inundamos la pantalla con la lluvia de corazones y globos!
    st.markdown(generar_lluvia_corazones(), unsafe_allow_html=True)
    st.balloons()
    
    # 2. Tu mensaje exacto, en grande y brillante
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; color: #ff1493; font-size: 60px; font-weight: bold;'>¡Te amooo mashhhh! ❤️✨💖</h1>", unsafe_allow_html=True)

elif boton_no:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align: center; color: #ff1493; font-size: 50px; font-weight: bold;'>¡Ygual te amoo! 🥰❤️💖</h1>", unsafe_allow_html=True)