# Analise-risco-apostas-clientes-inadimplentes

🎲 Análise de Risco de Crédito: O Impacto das Bets na Inadimplência das Famílias

📌 O Problema de Negócio
Com a popularização das plataformas de apostas online (Bets) e cassinos virtuais, instituições financeiras enfrentam um novo desafio na concessão de crédito. O objetivo deste projeto é simular e analisar como o comprometimento da renda com jogos afeta diretamente a taxa de inadimplência (calote) em uma carteira de clientes pessoa física.

💡 A Solução Analítica
Devido ao sigilo bancário e à LGPD, não existem bases públicas granulares que cruzem CPFs inadimplentes com faturas de cassinos. Para contornar esse obstáculo, desenvolvi um pipeline de Engenharia de Dados gerando uma base sintética (fictícia, porém estatisticamente realista) com 5.000 perfis de clientes.

A regra de negócio central aplicada no motor de simulação foi: Clientes que comprometem mais de 15% de sua renda mensal com apostas possuem um salto exponencial na probabilidade de entrar em default (inadimplência).

🛠️ Stack Tecnológica
Python (`pandas`, `numpy`, `scikit-learn`): Geração da base sintética, simulação por regra determinística e baseline supervisionado auditável (`ml_baseline.py`).
Power BI: Ingestão de dados (Power Query), modelagem e desenvolvimento do dashboard interativo.
VS Code & Git: Ambiente de desenvolvimento e versionamento.

📊 Principais Achados & Baseline Supervisionado (`ml_baseline.py`)
> **Limitação Metodológica (Anti-Circularidade):** Os 5.000 perfis em `clientes_risco_apostas.csv` são **100% sintéticos** (`np.random.seed(42)`). A regra `comprometimento > 15%` → `P(inadimplência) = 0,75` (senão `0,10`) foi **codificada manualmente** em `gerador_dados.py`, e não descoberta em dados bancários reais. O script `ml_baseline.py` compara dois modelos `scikit-learn` ao **teto teórico de Bayes** (o oráculo que conhece a regra exata do gerador) em split estratificado 80/20 (`4.000` treino / `1.000` teste, taxa positiva no teste = `24,0%`):

| Modelo | ROC-AUC | PR-AUC | Brier Score | Acurácia | Matriz (`TN / FP / FN / TP`) |
| --- | :---: | :---: | :---: | :---: | :---: |
| `LogisticRegression` (padronizada) | 0.8009 | 0.6233 | 0.1311 | 0.8190 | `733 / 27 / 154 / 86` |
| `RandomForestClassifier` (`max_depth=6`, `n=200`) | 0.8075 | 0.6607 | 0.1106 | 0.8680 | `707 / 53 / 79 / 161` |
| `bayes_oracle_ceiling` (regra real do gerador) | 0.8039 | 0.5914 | 0.1091 | 0.8710 | `709 / 51 / 78 / 162` |

O `RandomForestClassifier` aproxima o teto de Bayes (`Brier 0.1106` vs. `0.1091`) porque a regra geradora é uma função degrau (`> 15%`); a pequena diferença acima do oráculo em `ROC-AUC` reflete apenas variância amostral em `n_test = 1.000`. Esses números **não validam** poder preditivo em crédito real.

🚀 Como reproduzir este projeto
```bash
git clone https://github.com/jAk7star/Analise-risco-apostas-clientes-inadimplentes.git
cd Analise-risco-apostas-clientes-inadimplentes
pip install -r requirements.txt
python gerador_dados.py
python ml_baseline.py
```
Abra o arquivo `Analise-Gasto-Mesal-Bets-Inadimplencia.pbix` no Power BI Desktop e atualize a fonte de dados para o CSV gerado.
