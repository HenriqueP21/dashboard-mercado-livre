import streamlit as st
import pandas as pd

from utils.conexao import conectar_banco


st.title('Visão Geral Financeira')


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
# KPIs
# =========================

revenue_total = df['revenue'].sum()

gmv_total = df['gmv'].sum()

media_ebit = (
    df['ebit_margin'].mean() * 100
)

media_selic = (
    df['selic'].mean() * 100
)

media_ipca = (
    df['ipca'].mean() * 100
)


col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        'Revenue Total',
        f'US$ {revenue_total:,.2f}'
    )

with col2:

    st.metric(
        'GMV Total',
        f'US$ {gmv_total:,.2f}'
    )

with col3:

    st.metric(
        'Média EBIT',
        f'{media_ebit:.2f}%'
    )


col4, col5 = st.columns(2)

with col4:

    st.metric(
        'Média Selic',
        f'{media_selic:.2f}%'
    )

with col5:

    st.metric(
        'Média IPCA',
        f'{media_ipca:.2f}%'
    )


st.subheader('Base Completa')

st.dataframe(df)