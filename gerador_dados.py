import pandas as pd
import numpy as np

# 1. Configurando o gerador para o resultado ser idêntico em qualquer computador
np.random.seed(42)
num_clientes = 5000

print("Iniciando a simulação de perfis de clientes...")

# 2. Gerando os perfis básicos (Idade e Renda)
ids = range(1, num_clientes + 1)
idades = np.random.randint(18, 65, size=num_clientes)
rendas = np.random.normal(loc=3500, scale=1500, size=num_clientes)
rendas = np.clip(rendas, 1412, 15000) # Renda entre o salário mínimo e 15k

# 3. Simulando gastos com apostas (Bets)
gastos_bets = np.random.exponential(scale=300, size=num_clientes)
gastos_bets = np.where(gastos_bets > rendas * 0.8, rendas * 0.8, gastos_bets) # Limite de 80% da renda

# 4. Calculando o Comprometimento da Renda
percentual_comprometido = gastos_bets / rendas

# 5. Aplicando a Regra de Negócio (A armadilha da inadimplência)
# Se gasta > 15% da renda em bets, chance de calote vai para 75%
probabilidade_calote = np.where(percentual_comprometido > 0.15, 0.75, 0.10)
inadimplente = [np.random.choice(['Sim', 'Não'], p=[prob, 1-prob]) for prob in probabilidade_calote]

# 6. Montando a Tabela (DataFrame)
df_clientes = pd.DataFrame({
    'ID_Cliente': ids,
    'Idade': idades.astype(int),
    'Renda_Mensal': np.round(rendas, 2),
    'Gasto_Mensal_Bets': np.round(gastos_bets, 2),
    'Comprometimento_Renda_%': np.round(percentual_comprometido * 100, 1),
    'Inadimplente': inadimplente
})

# 7. Salvando o arquivo em formato CSV (Padrão brasileiro: sep=';' e decimal=',')
df_clientes.to_csv('clientes_risco_apostas.csv', index=False, sep=';', decimal=',')

print("Sucesso! O arquivo 'clientes_risco_apostas.csv' com 5.000 linhas foi criado na sua pasta.")