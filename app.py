import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Titulo, Icone, layout
st.set_page_config (
    page_title='Estatisticas do Sao Paulo',
    page_icon='📊',
    layout='wide'
)

df = pd.read_csv('dados-spfc-limpo.csv')

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

header1, header2 = st.columns([1, 9])

with header1:
    st.image('spfc.webp', width=100)

with header2:
    st.title('TEMPORADA 2025')

jogos = len(df)
vitorias = (df['resultado'] == 'V').sum()
derrotas = (df['resultado'] == 'D').sum()
empates = (df['resultado'] == 'E').sum()
saldo = df['saldo'].sum()

pontos_conquistados = (vitorias * 3) + (empates * 1)
pontos_disputados = jogos * 3
aproveitamento = (pontos_conquistados / pontos_disputados) * 100

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric("Total de Jogos", f'{jogos}')
col2.metric("Vitorias", f'{vitorias}')
col3.metric("Derrotas", f'{derrotas}')
col4.metric("Empates", f'{empates}')
col5.metric("Saldo", f'{saldo}')
col6.metric("Aproveitamento", f'{aproveitamento:.0f}%')

col_graf1, col_graf2, col_graf3 = st.columns(3)



with col_graf1:
    df_jogos = df.copy()
    df_jogos['adversario'] = np.where(df_jogos['casa'] != 'São Paulo', df_jogos['casa'], df_jogos['visitante'])

    ranking = df_jogos.groupby('adversario')['resultado'].value_counts().unstack(fill_value=0)
    ranking = ranking.reset_index()
    
    for col in ['V', 'E', 'D']:
        if col not in ranking.columns:
            ranking[col] = 0

    ranking['total_jogos'] = ranking['V'] + ranking['E'] + ranking['D']
    ranking['aproveitamento_positivo'] = (ranking['V'] / ranking['total_jogos']) * 100
    ranking = ranking.sort_values(by='V', ascending=False)

    top_vitimas = ranking.nlargest(10, 'aproveitamento_positivo')
    top_vitimas['rotulo_customizado'] = top_vitimas['aproveitamento_positivo'].astype(str) + '%'

    grafico_top_vitimas = px.bar(
        top_vitimas,
        x='aproveitamento_positivo',
        y='adversario',
        orientation='h',
        title='TOP - MAIORES VITIMAS',
        color_discrete_sequence=['#D32F2F'],
        text='rotulo_customizado'
            
    )
    
    grafico_top_vitimas.update_xaxes(
        title_text=''
    )
    grafico_top_vitimas.update_yaxes(
        title_text=''
    )
    
    grafico_top_vitimas.update_yaxes(autorange='reversed')

    grafico_top_vitimas.update_traces(
        textposition='inside',
        cliponaxis=False,
        textangle=0
    )

    st.plotly_chart(grafico_top_vitimas, use_container_width=True)

with col_graf2:
    df = df.sort_values('data')
    df['pontos_acumulados'] = df['pontos'].cumsum()

    graf_pontos_acumulados = px.area(
        df,
        x='data',
        y='pontos_acumulados',
        title='Evolução da Pontuação',
        markers=True,
        color_discrete_sequence=['#D32F2F']
    )

    graf_pontos_acumulados.update_layout(
        xaxis=dict(
            dtick="M2", # de quanto em quanto vai mostrar no eixo
            tickformat="%b %Y"
        )
    )

    graf_pontos_acumulados.update_yaxes(
        gridcolor='LightGrey',
        griddash='dot',
        title_text=''
    )

    graf_pontos_acumulados.update_xaxes(
        title_text=''
    )

    st.plotly_chart(graf_pontos_acumulados, use_container_width=True)

with col_graf3:
    gols_marcados = df['gols_marcados'].sum()
    gols_sofridos = df['gols_sofridos'].sum()

    total = gols_marcados + gols_sofridos
    porcentagem_central = int((gols_marcados / total) * 100)
    valores = [int(gols_marcados), int(gols_sofridos)]
    labels = [f"Gols Marcados: \n{gols_marcados}", f"Gols Sofridos: \n{gols_sofridos}"]

    grafico_gols = px.pie(
        valores,
        values=valores,
        names=labels,
        hole=0.55,
        color_discrete_sequence=['#D32F2F', '#373737']
    )

    grafico_gols.add_annotation(
        text=f'{porcentagem_central}%', # O seu texto manual
        x=0.5, y=0.5,               # Posição central exata (coordenadas do papel)
        showarrow=False,
        font=dict(
            size=40,               
            color='white',          
            family="Arial Black"
        )            
    )
    
    st.plotly_chart(grafico_gols, use_container_width=True)

col_graf4, col_graf5, col_graf6 = st.columns(3)

with col_graf4:
    ranking['aproveitamento_negativo'] = (ranking['D'] / ranking['total_jogos']) * 100
    ranking = ranking.sort_values(by='D', ascending=False)
   
    top_pedras = ranking.nlargest(10, 'aproveitamento_negativo')
    top_pedras['rotulo_customizado'] = top_pedras['aproveitamento_negativo'].astype(str) + '%'

    grafico_top_pedras = px.bar(
        top_pedras,
        x='aproveitamento_negativo',
        y='adversario',
        orientation='h',
        title='TOP - PEDRAS NO SAPATO',
        color_discrete_sequence=['#D32F2F'],
        text='rotulo_customizado'
    )

    grafico_top_pedras.update_yaxes(
        title_text='',
        autorange='reversed'
    )

    grafico_top_pedras.update_xaxes(
        title_text=''
    )

  

    st.plotly_chart(grafico_top_pedras, use_container_width=True)

with col_graf5:
    st.subheader("Consistencia: Ataque vs Defesa")
    col_graf5_1, col_graf5_2 = st.columns(2)

    # casa
    sem_gols_c = ((df['gols_sofridos'] == 0) & (df['estadio'] == 'mandante')).sum()
    marcando_c = ((df['gols_marcados'] > 0) & (df['estadio'] == 'mandante')).sum()

    # fora
    sem_gols_f = ((df['gols_sofridos'] == 0) & (df['estadio'] == 'visitante')).sum()
    marcando_f = ((df['gols_marcados'] > 0) & (df['estadio'] == 'visitante')).sum()

    dados_jogos = pd.DataFrame({
        'tipo': ['casa', 'casa', 'fora', 'fora'],
        'categoria': ['Jogos sem sofrer gol', 'Jogos marcando gol', 'Jogos sem sofrer gol', 'Jogos marcando gol'],
        'valor': [sem_gols_c, marcando_c, sem_gols_f, marcando_f]
    })

    df_filtrado_casa = dados_jogos[dados_jogos['tipo'] == 'casa']
    df_filtrado_fora = dados_jogos[dados_jogos['tipo'] == 'fora']


    with col_graf5_1:
        grafico_jogos_casa = px.bar(
            df_filtrado_casa,
            x='categoria', 
            y='valor',
            color='categoria', 
            color_discrete_sequence=['#D32F2F', '#373737'],
            labels={'categoria': ''},
            text='valor'
        )

        grafico_jogos_casa.update_yaxes(
            title_text=''
        )

        grafico_jogos_casa.update_xaxes(
            title_text='Casa',
            showticklabels=False # Esconde os textos brancos no eixo X (opcional para visual clean)
        )

        grafico_jogos_casa.update_layout(
            height=338,
            margin=dict(l=0, r=0, t=0, b=0), 
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=8.2, 
                xanchor="center",
                x=0.5
            )
        )

        st.plotly_chart(grafico_jogos_casa, use_container_width=True)
    
    with col_graf5_2:
        grafico_jogos_fora = px.bar(
            df_filtrado_fora,
            x='categoria',
            y='valor',
            color_discrete_sequence=['#D32F2F', '#373737'],
            color='categoria',
            text='valor'
        )

        grafico_jogos_fora.update_xaxes(
            title_text='Fora',
            showticklabels=False
        )
        
        grafico_jogos_fora.update_yaxes(
            title_text=''
        )

        grafico_jogos_fora.update_layout(
            height=338,
            showlegend=False, 
            margin=dict(l=0, r=0, t=50, b=0)
        )
        

        st.plotly_chart(grafico_jogos_fora, use_container_width=True)



with col_graf6:
    st.subheader("Ataque e Defesa: Fora vs Casa")
    col_graf6_1, col_graf6_2 = st.columns(2)


    gols_sofridos_c = df.loc[df['estadio'] == 'mandante', 'gols_sofridos'].sum()
    gols_marcados_c = df.loc[df['estadio'] == 'mandante', 'gols_marcados'].sum()
    gols_sofridos_f = df.loc[df['estadio'] == 'visitante', 'gols_sofridos'].sum()
    gols_marcados_f = df.loc[df['estadio'] == 'visitante', 'gols_marcados'].sum()

    dados_gols = pd.DataFrame({
            'tipo': ['casa', 'casa', 'fora', 'fora'],
            'categoria': ['Gols Sofridos', 'Gols Marcados', 'Gols Sofridos', 'Gols Marcados'],
            'valor': [gols_sofridos_c, gols_marcados_c, gols_sofridos_f, gols_marcados_f]
        })
    
    df_filtrado_casa_gols = dados_gols[dados_gols['tipo'] == 'casa']
    df_filtrado_fora_gols = dados_gols[dados_gols['tipo'] == 'fora']
   

    with col_graf6_1:
        grafico_gols_casa = px.bar(
            df_filtrado_casa_gols,
            x='categoria', 
            y='valor',
            color='categoria', 
            color_discrete_sequence=['#D32F2F', '#373737'],
            labels={'categoria': ''},
            text='valor'
        )

        grafico_gols_casa.update_yaxes(
            title_text=''
        )

        grafico_gols_casa.update_xaxes(
            title_text='Casa',
            showticklabels=False # Esconde os textos brancos no eixo X (opcional para visual clean)
        )

        grafico_gols_casa.update_layout(
            height=338,
            margin=dict(l=0, r=0, t=0, b=0), 
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=8.2, 
                xanchor="center",
                x=0.5
            )
        )

        st.plotly_chart(grafico_gols_casa, use_container_width=True)
    
    with col_graf6_2:
        grafico_gols_fora = px.bar(
            df_filtrado_fora_gols,
            x='categoria',
            y='valor',
            color_discrete_sequence=['#D32F2F', '#373737'],
            color='categoria',
            text='valor'
        )

        grafico_gols_fora.update_xaxes(
            title_text='Fora',
            showticklabels=False
        )
        
        grafico_gols_fora.update_yaxes(
            title_text=''
        )

        grafico_gols_fora.update_layout(
            height=338,
            showlegend=False, 
            margin=dict(l=0, r=0, t=50, b=0)
        )
        

        st.plotly_chart(grafico_gols_fora, use_container_width=True)
