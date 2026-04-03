import streamlit as st
import pandas as pd
import plotly.express as px

# Titulo, Icone, layout
st.set_page_config (
    page_title='Temporada 2025',
    page_icon='📊',
    layout='wide'
)

df = pd.read_csv('dados-spfc-limpo.csv')
