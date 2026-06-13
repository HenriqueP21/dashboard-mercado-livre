import streamlit as st
import pandas as pd

from utils.conexao import conectar_banco

from utils.graficos import (
    grafico_revenue,
    grafico_gmv,
    grafico_yoy,
    grafico_ebit,
    grafico_selic_ipca
)


st.title('Análise Financeira')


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
# Filtros
# =========================

anos_disponiveis = sorted(df['ano'].dropna().unique())

anos = st.sidebar.multiselect(
    'Selecione os anos',
    anos_disponiveis,
    default=anos_disponiveis
)

df_filtrado = df[df['ano'].isin(anos)]

# =========================
# Gráficos
# =========================

st.plotly_chart(
    grafico_revenue(df_filtrado),
    use_container_width=True
)

st.plotly_chart(
    grafico_gmv(df_filtrado),
    use_container_width=True
)

st.plotly_chart(
    grafico_yoy(df_filtrado),
    use_container_width=True
)

st.plotly_chart(
    grafico_ebit(df_filtrado),
    use_container_width=True
)

st.plotly_chart(
    grafico_selic_ipca(df_filtrado),
    use_container_width=True
)