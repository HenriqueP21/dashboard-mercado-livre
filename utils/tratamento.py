import pandas as pd


# =========================
# Converte percentuais
# =========================

def converter_percentual(valor):

    if pd.isna(valor):
        return None

    # String
    if isinstance(valor, str):

        valor = valor.replace('%', '')
        valor = valor.replace(',', '.')

        try:
            valor = float(valor)
        except:
            return None

    # Se veio como 13.75
    if valor > 1:
        valor = valor / 100

    return valor


# =========================
# Tratamento principal
# =========================

def tratar_dados(df):

    df = df.dropna(how='all')

    df = df.drop_duplicates()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(' ', '_')
        .str.normalize('NFKD')
        .str.encode('ascii', errors='ignore')
        .str.decode('utf-8')
    )

    # =========================
    # Colunas percentuais
    # =========================

    colunas_percentuais = [
        'yoy_revenue',
        'ebit_margin',
        'brazil_growth',
        'selic',
        'ipca'
    ]

    for coluna in colunas_percentuais:

        if coluna in df.columns:

            df[coluna] = df[coluna].apply(
                converter_percentual
            )

    # =========================
    # Colunas numéricas
    # =========================

    colunas_numericas = [
        'revenue',
        'gmv',
        'itens_vendidos'
    ]

    for coluna in colunas_numericas:

        if coluna in df.columns:

            df[coluna] = (
                df[coluna]
                .astype(str)
                .str.replace('.', '', regex=False)
                .str.replace(',', '.', regex=False)
            )

            df[coluna] = pd.to_numeric(
                df[coluna],
                errors='coerce'
            )

    # =========================
    # Ordem temporal
    # =========================

    df['ordem_temporal'] = range(
        1,
        len(df) + 1
    )

    return df