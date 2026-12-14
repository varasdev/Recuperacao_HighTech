# Atividade B — Marketing digital e business

## Objetivo

Calcular indicadores de campanhas por canal, comparar o desempenho, produzir um ranking e criar um dashboard para apoiar uma recomendação didática de distribuição de verba.

## Arquivos

- `analise_campanhas.py`: script da atividade.
- `dados/atividade_b.csv`: base de campanhas simuladas.
- `resultados/resultados_atividade_b.csv`: dados agregados e métricas por canal.
- `resultados/ranking_marketing.csv`: canais ordenados por desempenho.
- `resultados/dashboard_marketing.png`: painel de gráficos.
- `resultados/relatorio_atividade_b.txt`: síntese e recomendação geradas.

## Tecnologias e instalação

Python 3, Pandas, Matplotlib e bibliotecas padrão (`pathlib`). Na raiz da entrega, instale as dependências:

```powershell
python -m pip install -r requisitos.txt
```

## Base de dados e indicadores

O CSV tem canal, impressões, cliques, investimento, conversões e receita. Os valores são **simulados**, sem vínculo com campanhas reais. A base contém um campo ausente e um canal com valores zerados para exercitar o tratamento dessas situações. Valores numéricos ausentes são substituídos por zero; divisão por zero retorna zero como marcador de taxa não calculável.

O programa calcula:

- CTR = cliques ÷ impressões × 100.
- CPC = investimento ÷ cliques.
- CPA = investimento ÷ conversões.
- Taxa de conversão = conversões ÷ cliques × 100.
- ROAS = receita ÷ investimento.
- ROI = (receita − investimento) ÷ investimento × 100.

Os totais são agregados por canal antes do cálculo das taxas. A recomendação ordena canais por ROAS e ROI e sugere ampliar testes gradualmente quando ROAS > 1.

## Como executar

A partir da raiz da entrega:

```powershell
python pratica\marketing\analise_campanhas.py
```

Os caminhos de entrada e saída são relativos à localização do script, não ao diretório de trabalho.

## Resultado da execução registrada e limitações

Na amostra ilustrativa, E-mail apresentou o maior ROAS (15,00). Isso não é resultado de campanha real. ROAS não basta para concluir lucratividade: margem, atribuição, sazonalidade, qualidade dos dados e incrementabilidade também precisam ser avaliadas. A recomendação gerada é apenas didática e não substitui análise de negócio.

O código executa localmente e não acessa APIs nem a internet.
