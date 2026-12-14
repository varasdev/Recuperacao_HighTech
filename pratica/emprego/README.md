# Atividade A — Emprego e tecnologia no Brasil

## Objetivo

Analisar, de forma didática, a exposição ocupacional à automação por setor econômico, praticando leitura de CSV, classificação, agregação, visualização e interpretação crítica.

## Arquivos

- `analise_emprego.py`: script da atividade.
- `dados/atividade_a.csv`: base de entrada simulada.
- `resultados/resultados_atividade_a.csv`: médias e quantidades por setor.
- `resultados/grafico_atividade_a.png`: comparação gráfica das médias.
- `resultados/relatorio_atividade_a.txt`: síntese textual gerada pelo programa.

## Tecnologias

Python 3, Pandas, Matplotlib e bibliotecas padrão (`pathlib`). Instale Pandas e Matplotlib uma vez a partir da raiz da entrega:

```powershell
python -m pip install -r requisitos.txt
```

## Base de dados e cálculos

O CSV contém setor, ocupação e índice de exposição entre 0 e 100. **Todos os valores são simulados** e não representam estimativas oficiais ou dados fornecidos pelo IBGE, IPEA, OIT ou World Economic Forum.

O programa classifica a exposição em faixas didáticas (baixa: 0–33; média: acima de 33 até 66; alta: acima de 66), calcula média e quantidade de ocupações por setor e ordena os setores pela média. A exposição de tarefas à tecnologia não significa necessariamente eliminação de uma ocupação.

## Como executar

A partir da raiz da entrega:

```powershell
python pratica\emprego\analise_emprego.py
```

Os caminhos dos dados e resultados são calculados com `pathlib` a partir da localização do script, portanto também é possível executá-lo com outro diretório de trabalho.

## Resultado da execução registrada

A amostra simulada tem 15 ocupações em cinco setores. Comércio apresentou a maior média, aproximadamente **60,3/100**, classificada como média pelas faixas didáticas. Consulte os CSVs e o relatório gerado em `resultados/`; não generalize esse resultado para o mercado de trabalho brasileiro.

## Limitações e referências

A amostra é pequena e fictícia; os limites de classificação são pedagógicos, não uma escala oficial. As referências abaixo fornecem contexto teórico, não são a fonte dos dados:

- IBGE. **PNAD Contínua — Pesquisa Nacional por Amostra de Domicílios Contínua**. Estatísticas sobre força de trabalho, ocupação e atividade econômica. <https://www.ibge.gov.br/estatisticas/sociais/trabalho/2511-np-pnad-continua.html>
- IPEA. KUBOTA, Luis Claudio; MACIENTE, Aguinaldo Nogueira. **Propensão à Automação das Tarefas Ocupacionais no Brasil**. Radar, n. 61, 2022. <https://ipea.gov.br/portal/radar/temasradar/mercado-de-trabalho-2/14549-propensao-a-automacao-das-tarefas-ocupacionais-no-brasil>
- OIT. **Generative AI and Jobs: A global analysis of potential effects on job quantity and quality**. 2023. <https://www.ilo.org/publications/generative-ai-and-jobs-global-analysis-potential-effects-job-quantity-and>
- World Economic Forum. **The Future of Jobs Report 2025**. <https://www.weforum.org/publications/the-future-of-jobs-report-2025/>

Os programas não acessam APIs nem a internet durante a execução.
