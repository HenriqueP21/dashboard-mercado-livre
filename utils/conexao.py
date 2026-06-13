from sqlalchemy import create_engine


def conectar_banco():
    engine = create_engine(
        'sqlite:///banco.db'
    )

    return engine