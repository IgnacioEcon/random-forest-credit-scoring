import streamlit as st

st.set_page_config(
    page_title="Portafolio | Ignacio Del Bianco", 
    layout="wide", 
    page_icon="📈"
)

# --- Encabezado Principal ---
st.title("📈 Data Science Aplicada a la Economía y Finanzas")
st.subheader("Portafolio | Ignacio Del Bianco")

st.markdown("""
¡Bienvenido/a a mi portafolio interactivo! 

En este espacio presento desarrollos de **Machine Learning, Econometría y Análisis Cuantitativo**, aplicando el rigor del análisis económico a la resolución de problemas financieros y evaluación de datos.
""")

st.markdown("---")

# --- Acerca de mí ---
st.header("👤 Acerca de mí")
st.write(
    "Soy Licenciado en Economía por la Universidad de Buenos Aires (UBA), recién graduado. "
    "Estoy formándome de forma constante en Python para análisis de datos y ciencia de datos, y "
    "me interesan particularmente las áreas de riesgo de mercado, análisis cuantitativo y ciencia "
    "de datos aplicada a finanzas."
    "                             "
    "Actualmente en búsqueda de mi primera experiencia laboral formal, donde pueda combinar "
    "rigor analítico con programación aplicada."
)

st.markdown("---")

# --- Mis Proyectos ---
st.header("🚀 Proyectos Destacados")

st.subheader("1. Score de Riesgo Crediticio (Taiwan Dataset)")
st.write(
    "Modelo de Machine Learning basado en **Random Forest** desarrollado para evaluar la probabilidad "
    "de *default* en tarjetas de crédito. A partir de variables financieras y demográficas, el algoritmo "
    "clasifica el nivel de riesgo del cliente para apoyar la toma de decisiones crediticias."
)

st.image("taiwan.PNG", use_container_width=True)

col_proj1, col_proj2 = st.columns(2)

with col_proj1:
    st.markdown("[👉 **Probar la App Interactiva**](https://credit-scoring-taiwan.streamlit.app)")

with col_proj2:
    st.markdown("[💻 **Ver Código en GitHub**](https://github.com/IgnacioEcon/credit-scoring-taiwan)")

st.markdown("---")

# --- Contacto ---
st.header("📬 Contacto")
st.write(
    "Si querés ponerte en contacto conmigo para oportunidades laborales, "
    "proyectos o colaborar en análisis cuantitativo, podés encontrarme en:"
)

col_contact1, col_contact2, col_contact3 = st.columns(3)

with col_contact1:
    st.markdown("[📧 Mi Email](mailto:ignaciodelbianco12@gmail.com)")

with col_contact2:
    st.markdown("[💼 Mi Perfil de LinkedIn](https://www.linkedin.com/in/ignaciodelbianco)")

with col_contact3:
    st.markdown("[📂 Mi Usuario de GitHub](https://github.com/IgnacioEcon)")
