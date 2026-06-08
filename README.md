# Qual é o melhor plano? — Megaline (TripleTen MBA)

Análise estatística dos planos pré-pagos **Surf** e **Ultimate** da operadora Megaline.

## Objetivo

Determinar qual plano gera mais receita para orientar o orçamento de publicidade, com base em 500 clientes (chamadas, mensagens e internet em 2018).

## Notebook

📓 **[megaline_mba_projeto.ipynb](./megaline_mba_projeto.ipynb)** — projeto completo (Etapas 1–5)

Visualização interativa no nbviewer:
https://nbviewer.org/github/CaioBorges-05/megaline-mba-projeto/blob/master/megaline_mba_projeto.ipynb

## Principais conclusões

| Métrica | Surf | Ultimate |
|---------|------|----------|
| Receita média/mês | $60,71 | **$72,31** |
| Receita total | **$95.491** | $52.066 |
| Clientes | 339 | 161 |

- **Teste Surf vs Ultimate:** diferença significativa (p ≈ 3,17×10⁻¹⁵)
- **Teste NY-NJ vs demais:** diferença significativa (p ≈ 0,034)
- **Driver principal:** excedente de internet no plano Surf

## Datasets

Arquivos em `datasets/` (mesmos da plataforma TripleTen):

- `megaline_plans.csv`
- `megaline_users.csv`
- `megaline_calls.csv`
- `megaline_messages.csv`
- `megaline_internet.csv`

## Como executar

```bash
pip install pandas numpy matplotlib seaborn scipy jupyter
jupyter notebook megaline_mba_projeto.ipynb
```

Na TripleTen, use o caminho `/datasets/megaline_*.csv`. Localmente, use `datasets/megaline_*.csv`.

## Autor

Caio Borges de Oliveira — Projeto MBA Data Scientist (TripleTen)
