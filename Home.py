import streamlit as st

st.set_page_config(page_title="Roger Mendoza | Data Engineer", layout="wide")

# Estilo personalizado para las tarjetas de habilidades
st.markdown("""
    <style>
    .skill-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #003366;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Encabezado Principal
col_title, col_logo = st.columns([3, 1])
with col_title:
    st.title("🚀 Roger Mendoza")
    st.subheader("Ingeniero en Ciencia de Datos | Especialista en Optimización Operativa")
    st.write("📍 Barranquilla, Colombia")

# Sección Sobre Mí
st.write("---")
col_info, col_img = st.columns([2, 1])

with col_info:
    with st.container(border=True):
        st.write("### 👤 Perfil Profesional")
        st.write("""
        Apasionado por transformar la complejidad de los datos brutos en **claridad estratégica**. 
        Con formación en Ingeniería en Ciencia de Datos y certificaciones de **IBM** y **Google**, 
        me especializo en diseñar soluciones que no solo visualizan información, sino que optimizan procesos críticos.
        
        Mi enfoque se centra en la **automatización**: he logrado reducir tiempos de entrega de reportes en un **40%**, 
        permitiendo que los equipos tomen decisiones basadas en evidencia en tiempo real.
        """)

with col_img:
    # Aquí puedes poner tu foto real. Por ahora un placeholder elegante.
    st.image("https://cdn-icons-png.flaticon.com/512/6840/6840478.png", width=200)

# Sección de Habilidades (Stack Tecnológico)
st.write("### 🛠️ Stack Tecnológico")
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown('<div class="skill-card"><b>🐍 Lenguajes y Core</b><br>Python, SQL, R</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="skill-card"><b>📊 Visualización y BI</b><br>Power BI, Tableau, Excel Avanzado</div>', unsafe_allow_html=True)

with c3:
    st.markdown('<div class="skill-card"><b>🤖 Inteligencia Artificial</b><br>Machine Learning, Google Gemini, NLP</div>', unsafe_allow_html=True)