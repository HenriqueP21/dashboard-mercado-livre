import streamlit as st


st.set_page_config(
    page_title='Dashboard Mercado Livre',
    layout='wide',
    initial_sidebar_state='expanded'
)


st.title(
    'Dashboard Financeiro — Mercado Livre (2020–2025)'
)

st.markdown(
    '''
    Análise financeira do Mercado Livre entre 2020 e 2025.

    Este dashboard apresenta indicadores financeiros, crescimento da receita,
    evolução do GMV, impacto da taxa Selic, IPCA e outros indicadores
    relevantes para análise da saúde financeira do Mercado Livre.
    '''
)

# Imagem da página inicial
st.image(
    'assets/imgs/pagina_inicial.png',
    use_container_width=True
)

st.sidebar.success(
    'Selecione uma página'
)