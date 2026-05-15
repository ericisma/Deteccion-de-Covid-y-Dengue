import streamlit as st

def mostrar_resultados(prob_covid, prob_dengue):

    st.divider()

    st.subheader("📊 Resultado del análisis")

    st.write(f"COVID: {prob_covid:.2%}")
    st.progress(float(prob_covid))

    st.write(f"Dengue: {prob_dengue:.2%}")
    st.progress(float(prob_dengue))

    st.divider()

    if prob_covid > prob_dengue:

        st.success("🦠 Diagnóstico probable: COVID")

        st.info("""
Los síntomas analizados coinciden más
con un cuadro compatible con COVID-19.
""")

    else:

        st.error("🦟 Diagnóstico probable: DENGUE")

        st.warning("""
Los síntomas y factores epidemiológicos
coinciden más con Dengue.
""")