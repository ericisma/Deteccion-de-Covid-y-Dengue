import streamlit as st
from modelo import crear_modelo
from resultado import mostrar_resultados

# =========================================
# CONFIGURACIÓN
# =========================================

st.set_page_config(
    page_title="Diagnóstico Bayesiano",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Sistema de Diagnóstico")
st.subheader("Detección de COVID o Dengue")

st.write("""
EL sistema utiliza una Red Bayesiana
para estimar probabilidades diagnósticas.
""")

# =========================================
# MODELO
# =========================================

modelo, inferencia = crear_modelo()

# =========================================
# FORMULARIO
# =========================================

main_col1, divider_col, main_col2 = st.columns([1.5, 0.1, 1])

with main_col1:
    st.header("📋 Síntomas")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fiebre = st.checkbox("Fiebre")
        tos = st.checkbox("Tos")
        garganta = st.checkbox("Dolor de garganta")
        muscular = st.checkbox("Dolor muscular")
    
    with col2:
        olfato = st.checkbox("Pérdida de olfato")
        respiratoria = st.checkbox("Dificultad respiratoria")
        ojos = st.checkbox("Dolor detrás de los ojos")
        diarrea = st.checkbox("Diarrea")
    
    with col3:
        nauseas = st.checkbox("Náuseas")
        articular = st.checkbox("Dolor articular")
        sangrado = st.checkbox("Sangrado nasal")

with divider_col:
    st.markdown('<div style="border-left: 1px solid #555; height: 250px; margin-left: 50%; margin-top: 20px;"></div>', unsafe_allow_html=True)

with main_col2:
    st.header("🌎 Factores epidemiológicos")
    
    col4, col5 = st.columns(2)
    
    with col4:
        mosquito = st.checkbox("Picaduras de mosquito")
        contacto = st.checkbox("Contacto con infectados")
    
    with col5:
        viajes = st.checkbox("Viajes recientes")
        vacuna = st.checkbox("Vacunación COVID")

# =========================================
# ANÁLISIS
# =========================================

if st.button("🔍 Analizar paciente"):

    evidencia = {
        "Fiebre": "Si" if fiebre else "No",
        "Tos": "Si" if tos else "No",
        "DolorGarganta": "Si" if garganta else "No",
        "DolorMuscular": "Si" if muscular else "No",
        "PerdidaOlfato": "Si" if olfato else "No",
        "DificultadRespiratoria": "Si" if respiratoria else "No",
        "DolorOjos": "Si" if ojos else "No",
        "Diarrea": "Si" if diarrea else "No",
        "Nauseas": "Si" if nauseas else "No",
        "DolorArticular": "Si" if articular else "No",
        "SangradoNasal": "Si" if sangrado else "No",
        "PicadurasMosquito": "Si" if mosquito else "No",
        "ContactoInfectados": "Si" if contacto else "No",
        "ViajesRecientes": "Si" if viajes else "No",
        "VacunacionCOVID": "Si" if vacuna else "No"
    }

    resultado = inferencia.query(
        variables=["Enfermedad"],
        evidence=evidencia
    )

    prob_covid = resultado.values[0]
    prob_dengue = resultado.values[1]

    mostrar_resultados(prob_covid, prob_dengue)