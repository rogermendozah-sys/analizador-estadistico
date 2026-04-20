import streamlit as st

st.set_page_config(page_title="Contacto - Roger Mendoza")

st.title("📧 Contacto")
st.write("¡Conectemos para transformar datos en decisiones!")

# Columnas para botones de contacto
col1, col2 = st.columns(2)

with col1:
    st.link_button("🤝 Mi LinkedIn Profesional", "https://www.linkedin.com/in/roger-mendoza-datos")

with col2:
    st.link_button("💻 Mi Repositorio GitHub", "https://github.com/tu-usuario") # Cambia tu usuario

st.write("---")
st.write("### 🎓 Certificaciones Destacadas")
st.write("✅ **Machine Learning Specialization** - IBM")
st.write("✅ **Generative AI for Data Engineers** - Google")
st.write("✅ **Análisis de Datos y Big Data** - AvanzaTech")

with st.container(border=True):
    st.write("📫 **Correo Electrónico:**")
    st.code("roger_dmendoza@hotmail.com", language=None)