import streamlit as st
import pandas as pd
import plotly.express as px

# Titulo, Icone, layout
st.set_page_config (
    page_title='Estatisticas do Sao Paulo',
    page_icon='📊',
    layout='wide'
)

df = pd.read_csv('dados-spfc-limpo.csv')

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


st.title('TEMPORADA 2025')

jogos = len(df)
vitorias = (df['resultado'] == 'V').sum()
derrotas = (df['resultado'] == 'D').sum()
empates = (df['resultado'] == 'E').sum()

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric("Total de Jogos", f'{jogos}')