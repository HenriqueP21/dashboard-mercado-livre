import streamlit as st
import pandas as pd
import plotly.express as px

from utils.conexao import conectar_banco


st.title('Gráficos Interativos')


@st.cache_data
def carregar_dados():

    engine = conectar_banco()

    df = pd.read_sql(
        'SELECT * FROM financeiro_mercado_livre',
        engine
    )

    return df


df = carregar_dados()

# =========================
# Limpeza dos dados
# =========================

df = df.dropna(
    subset=[
        'ano',
        'revenue',
        'gmv',
        'itens_vendidos'
    ]
)

# =========================
# Pizza
# =========================

fig_pizza = px.pie(
    df,
    names='ano',
    values='revenue',
    title='Participação da Revenue por Ano'
)

st.plotly_chart(
    fig_pizza,
    use_container_width=True
)

# =========================
# Scatter
# =========================

fig_scatter = px.scatter(
    df,
    x='revenue',
    y='gmv',
    size='itens_vendidos',
    color='ano',
    title='Revenue x GMV'
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)

# =========================
# Heatmap
# =========================

df['selic_percentual'] = (
    df['selic'].fillna(0) * 100
)

df['ipca_percentual'] = (
    df['ipca'].fillna(0) * 100
)

fig_heat = px.density_heatmap(
    df,
    x='selic_percentual',
    y='ipca_percentual',
    title='Densidade Selic x IPCA'
)

st.plotly_chart(
    fig_heat,
    use_container_width=True
)