import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Tabela de Exoplanetas", layout="wide")
st.title("Tabela 1: Dados dos Exoplanetas e sua estrela")

dados = [
    {
        'Nome da Estrela': 'BD-14 3065 A',
        'Nome do exoplaneta': 'BD-14 3065 b',
        'Período Orbital': 4.2889731,
        'Massa da estrela': 1.41,
        'Temperatura': 6935,
        'Raio da estrela': 2.35,
        'Amp': 1210,
        'Profundidade': 0.649,
        'Excentricidade': 0.066
    },
    {
        'Nome da Estrela': 'CoRoT-10',
        'Nome do exoplaneta': 'CoRoT-10 b',
        'Período Orbital': 13.2406,
        'Massa da estrela': 0.89,
        'Temperatura': 5075,
        'Raio da estrela': 0.79,
        'Amp': 301,
        'Profundidade': 1.61036,
        'Excentricidade': 0.53
    },
    {
        'Nome da Estrela': 'EPIC 220674823',
        'Nome do exoplaneta': 'EPIC 220674823 b',
        'Período Orbital': 0.5713127,
        'Massa da estrela': 0.913,
        'Temperatura': 5578,
        'Raio da estrela': 0.99,
        'Amp': 6.36,
        'Profundidade': 0.02410,
        'Excentricidade': 0
    }
]

df = pd.DataFrame(dados)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=False,
    column_config={
        "Nome da Estrela": st.column_config.TextColumn("Nome da Estrela", width="medium"),
        "Nome do exoplaneta": st.column_config.TextColumn("Nome do Exoplaneta", width="medium"),
        "Período Orbital": st.column_config.NumberColumn("Período Orbital (dias)", format="%.5f"),
        "Massa da estrela": st.column_config.NumberColumn("Massa da Estrela(M☉)", format="%.2f"),
        "Temperatura": st.column_config.NumberColumn("Temperatura(K)", format="%d"),
        "Raio da estrela": st.column_config.NumberColumn("Raio da Estrela(R☉)", format="%.2f"),
        "Amp": st.column_config.NumberColumn("Amplitude da Vel. Radial(m/s)", format="%.3f"),
        "Profundidade": st.column_config.NumberColumn("Prof. de Trânsito(%)", format="%.4f"),
        "Excentricidade": st.column_config.NumberColumn("Excentricidade", format="%.3f")
    }
)

# Opções de download
st.subheader("Exportar Dados")

col1, col2 = st.columns(2)
with col1:
    if st.button("Download CSV"):
        csv = df.to_csv(index=False)
        st.download_button(
            label="Baixar CSV",
            data=csv,
            file_name="exoplanetas_completo.csv",
            mime="text/csv"
        )

with col2:
    if st.button("Mostrar DataFrame raw"):
        st.write(df)

# Informações adicionais
st.sidebar.markdown("""
### Informações:
- **M☉**: Massas solares
- **R☉**: Raios solares  
- **K**: Kelvin
- **m/s**: metros por segundo
""")