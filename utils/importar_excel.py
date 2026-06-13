import pandas as pd

from utils.conexao import conectar_banco
from utils.tratamento import tratar_dados


CAMINHO_ARQUIVO = (
    'data/Sprint III - Mercado Livre.xlsx'
)


def importar_excel():

    # Lê Excel
    df = pd.read_excel(
        CAMINHO_ARQUIVO
    )

    # Trata dados
    df = tratar_dados(df)

    # Conecta banco
    engine = conectar_banco()

    # Salva banco
    df.to_sql(
        'financeiro_mercado_livre',
        con=engine,
        if_exists='replace',
        index=False
    )

    print('\\nBanco criado com sucesso!\\n')

    print(df.head())

    print('\\nTipos:\\n')

    print(df.dtypes)


if __name__ == '__main__':
    importar_excel()