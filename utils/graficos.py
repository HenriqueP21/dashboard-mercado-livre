import plotly.express as px


# =========================
# Revenue
# =========================

def grafico_revenue(df):

    fig = px.line(
        df,
        x='trimestre',
        y='revenue',
        color='ano',
        markers=True,
        title='Revenue por Trimestre'
    )

    fig.update_layout(
        template='plotly_dark'
    )

    return fig


# =========================
# GMV
# =========================

def grafico_gmv(df):

    fig = px.area(
        df,
        x='trimestre',
        y='gmv',
        color='ano',
        title='GMV por Trimestre'
    )

    fig.update_layout(
        template='plotly_dark'
    )

    return fig


# =========================
# YoY Revenue
# =========================

def grafico_yoy(df):

    df['yoy_percentual'] = (
        df['yoy_revenue'] * 100
    )

    fig = px.bar(
        df,
        x='trimestre',
        y='yoy_percentual',
        color='ano',
        title='YoY Revenue (%)'
    )

    fig.update_layout(
        template='plotly_dark'
    )

    return fig


# =========================
# EBIT Margin
# =========================

def grafico_ebit(df):

    df['ebit_percentual'] = (
        df['ebit_margin'] * 100
    )

    fig = px.line(
        df,
        x='trimestre',
        y='ebit_percentual',
        color='ano',
        markers=True,
        title='EBIT Margin (%)'
    )

    fig.update_layout(
        template='plotly_dark'
    )

    return fig


# =========================
# Selic x IPCA
# =========================

def grafico_selic_ipca(df):

    df['selic_percentual'] = (
        df['selic'] * 100
    )

    df['ipca_percentual'] = (
        df['ipca'] * 100
    )

    fig = px.scatter(
        df,
        x='selic_percentual',
        y='ipca_percentual',
        color='ano',
        size='revenue',
        title='Selic x IPCA'
    )

    fig.update_layout(
        template='plotly_dark'
    )

    return fig