import matplotlib.pyplot as plt
import os

def gerar_relatorio(df, arquivo):

    media_programa = df.groupby('programa')['audiencia'].mean()
    melhor_programa = media_programa.idxmax()
    pior_programa = media_programa.idxmin()

    media_horario = df.groupby('horario')['audiencia'].mean()
    melhor_horario = media_horario.idxmax()

    nome_arquivo = os.path.splitext(arquivo)[0]

    relatorio_texto = f"""

RELATORIO DE AUDIENCIA

Arquivo analisado: {arquivo}

Melhor programa: {melhor_programa}
Pior programa: {pior_programa}

Melhor horario: {melhor_horario}

MEDIA POR PROGRAMA:
{media_programa.to_string()}

RECOMENDACAO:
Investir mais no horario {melhor_horario} com o programa {melhor_programa}.
"""

    # CRIAR PASTA GRAFICOS
    pasta_graficos = 'relatorios/graficos'

    if not os.path.exists(pasta_graficos):
        os.makedirs(pasta_graficos)

    # ============================================
    # GRAFICO POR PROGRAMA
    # ============================================

    plt.figure()
    media_programa.plot(kind='bar')
    plt.title('Audiencia Media por Programa')
    plt.ylabel('Audiencia')
    plt.xlabel('Programa')
    plt.xticks(rotation=45)
    plt.tight_layout()

    caminho_grafico1 = os.path.join(pasta_graficos, f'grafico_programa_{nome_arquivo}.png')
    plt.savefig(caminho_grafico1)
    plt.close()

    # ============================================
    # GRAFICO POR HORARIO
    # ============================================

    plt.figure()
    media_horario.plot(kind='bar')
    plt.title('Audiencia Media por Horario')
    plt.ylabel('Audiencia')
    plt.xlabel('Horario')
    plt.xticks(rotation=45)
    plt.tight_layout()

    caminho_grafico2 = os.path.join(pasta_graficos, f'grafico_horario_{nome_arquivo}.png')
    plt.savefig(caminho_grafico2)
    plt.close()

    print(f'✔ Gráficos gerados em: {pasta_graficos}')

    return relatorio_texto