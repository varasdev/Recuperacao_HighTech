# Atividade C — Pesquisa de mercado e competitividade

## Objetivo

Comparar ofertas de produtos e concorrentes a partir de CSV local, resumir preços e avaliações e levantar hipóteses de oportunidade comercial com um mapa de posicionamento.

## Arquivos

- `pesquisa_mercado.py`: script da atividade.
- `dados/atividade_c.csv`: base local de produtos e ofertas simuladas.
- `resultados/resultados_atividade_c.csv`: ofertas com indicadores comparativos.
- `resultados/resumo_categorias_atividade_c.csv`: médias e contagens por categoria.
- `resultados/mapa_competitivo.png`: gráfico de preço versus avaliação.
- `resultados/relatorio_atividade_c.txt`: resumo competitivo gerado.

## Tecnologias e instalação

Python 3, Pandas, Matplotlib e bibliotecas padrão (`pathlib`). A partir da raiz da entrega:

```powershell
python -m pip install -r requisitos.txt
```

## Base de dados e análises

As colunas são produto, marca, categoria, loja, preço, avaliação e quantidade de avaliações. A base é **inteiramente simulada**, inclui avaliações ausentes e não corresponde a preços ou produtos pesquisados na internet.

O programa calcula preços médios por categoria e produto, identifica ofertas mais baratas e mais caras por produto, compara avaliações e marca uma oportunidade didática quando o preço fica abaixo da média do mesmo produto e a avaliação é igual ou superior à média da categoria. O mapa mostra preço no eixo horizontal, avaliação no vertical e usa o tamanho do ponto para indicar quantidade de avaliações quando disponível.

Avaliações são um indicador de **qualidade percebida**, não uma comprovação de qualidade técnica.

## Como executar

A partir da raiz da entrega:

```powershell
python pratica\pesquisa\pesquisa_mercado.py
```

O script localiza CSV e resultados a partir de seu próprio caminho, mesmo se iniciado de outro diretório.

## Resultado da execução registrada e limitações

Na base simulada, foram analisadas 15 ofertas, com preço médio geral de R$ 375,90, e três ofertas atenderam ao critério didático de oportunidade. A amostra é pequena, fictícia e não representativa; os resultados não constituem recomendação comercial.

Não há coleta automática na internet. Uma pesquisa futura deve respeitar termos de uso dos sites e regras legais e técnicas aplicáveis. O `robots.txt` comunica orientações para crawlers, mas não substitui autorização ou os termos de serviço. Disponibilidade, frete, período, viés de avaliações e número de observações limitam comparações.
