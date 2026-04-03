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


st.title('Temporada 2025')
