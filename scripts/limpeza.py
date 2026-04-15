import pandas as pd

def limpar_dados(df):
    df['programa'] = df['programa'].str.strip().str.lower()
    df['horario'] = df['horario'].str.strip()

    df['data'] = pd.to_datetime(df['data'], errors='coerce')
    df['audiencia'] = pd.to_numeric(df['audiencia'], errors='coerce')

    df['audiencia'] = df.groupby('programa')['audiencia'].transform(
        lambda x: x.fillna(x.mean())
    )

    return df