import pandas as pd
import os
import sys

from limpeza import limpar_dados
from analise import gerar_relatorio

# ============================================
#   1. PEGAR NOME DO ARQUIVO
# ============================================

if len(sys.argv) < 2:
    print('Nenhum arquivo informado, usando o padrão: audiencia.csv')
    arquivo = 'audiencia.csv'
else:
    arquivo = sys.argv[1]

# ============================================
#   2. DEFINIR CAMINHOS
# ============================================

caminho_entrada = os.path.join('dados', arquivo)
caminho_saida = os.path.join('dados', f'limpo_{arquivo}')

# ============================================
#   3. VERIFICAR SE EXISTE
# ============================================

if not os.path.exists(caminho_entrada):
    print('Arquivo não encontrado!')
    exit()

# ============================================
#   4. CARREGAR DADOS
# ============================================

if arquivo.endswith('.csv'):
    df = pd.read_csv(caminho_entrada)
elif arquivo.endswith('.xlsx'):
    df = pd.read_excel(caminho_entrada)
else:
    print('Formato não suportado!')
    exit()

df.columns = df.columns.str.strip().str.lower()

print('Arquivo carregado com sucesso ✔')

# ============================================
#   5. VALIDAR COLUNAS
# ============================================

colunas_esperadas = ['data', 'programa', 'horario', 'audiencia']

for col in colunas_esperadas:
    if col not in df.columns:
        print(f'Erro: coluna "{col}" não encontrada!')

        if not os.path.exists('erros'):
            os.makedirs('erros')

        os.rename(caminho_entrada, os.path.join('erros', arquivo))

        print('Arquivo movido para pasta erros/')
        exit()

print('Validação OK ✔')

# ============================================
#   6. LIMPAR DADOS
# ============================================

df = limpar_dados(df)

print('Dados limpos ✔')

# ============================================
#   7. SALVAR ARQUIVO LIMPO
# ============================================

df.to_csv(caminho_saida, index=False)

print(f'Arquivo limpo salvo em: {caminho_saida}')

# ============================================
#   8. GERAR RELATORIO
# ============================================

relatorio = gerar_relatorio(df, arquivo)

# criar pasta relatorios
if not os.path.exists('relatorios'):
    os.makedirs('relatorios')

nome_arquivo = os.path.splitext(arquivo)[0]
caminho_relatorio = os.path.join('relatorios', f'analise_{nome_arquivo}.txt')

with open(caminho_relatorio, 'w') as f:
    f.write(relatorio)

print(f'Relatório gerado em: {caminho_relatorio}')

# ============================================
#   9. FINAL
# ============================================

print('Processo finalizado com sucesso 🚀')
print(df.columns)