# Analise-risco-apostas-clientes-inadimplentes

🎲 Análise de Risco de Crédito: O Impacto das Bets na Inadimplência das Famílias

📌 O Problema de Negócio
Com a popularização das plataformas de apostas online (Bets) e cassinos virtuais, instituições financeiras enfrentam um novo desafio na concessão de crédito. O objetivo deste projeto é simular e analisar como o comprometimento da renda com jogos afeta diretamente a taxa de inadimplência (calote) em uma carteira de clientes pessoa física.

💡 A Solução Analítica
Devido ao sigilo bancário e à LGPD, não existem bases públicas granulares que cruzem CPFs inadimplentes com faturas de cassinos. Para contornar esse obstáculo, desenvolvi um pipeline de Engenharia de Dados gerando uma base sintética (fictícia, porém estatisticamente realista) com 5.000 perfis de clientes.

A regra de negócio central aplicada no motor de simulação foi: Clientes que comprometem mais de 15% de sua renda mensal com apostas possuem um salto exponencial na probabilidade de entrar em default (inadimplência).

🛠️ Stack Tecnológica
Python (Pandas, Numpy): Geração da base de dados, modelagem matemática, inserção das regras de risco e exportação.
Power BI: Ingestão de dados (Power Query), modelagem e desenvolvimento do dashboard interativo.
VS Code & Git: Ambiente de desenvolvimento e versionamento.

📊 Principais Insights do Dashboard
O Ponto de Ruptura: A análise visual de dispersão prova que a faixa de segurança do crédito se rompe quando o gasto com apostas ultrapassa a barreira de 15% do orçamento familiar.
Perfil de Risco: Clientes classificados como inadimplentes ("Sim") apresentam uma média de comprometimento de renda quase 3x maior do que a carteira adimplente.

🚀 Como reproduzir este projeto
Clone este repositório: git clone https://github.com/seu-usuario/Analise-risco-apostas-clientes-inadimplentes.git
Execute o script Python gerador_dados.py para gerar a sua própria base de dados atualizada.
Abra o arquivo projeto_risco_apostas.pbix no Power BI Desktop e atualize a fonte de dados para o arquivo CSV recém-criado.
