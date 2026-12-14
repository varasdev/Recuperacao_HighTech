"""Atividade C: comparação competitiva de preços e avaliações em CSV local."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "dados" / "atividade_c.csv"
OUT = ROOT / "resultados"
NUMERICAS = ["preco", "avaliacao", "quantidade_avaliacoes"]


def main():
    OUT.mkdir(exist_ok=True)
    df = pd.read_csv(CSV_PATH)
    obrigatorias = {"produto", "marca", "categoria", "loja", *NUMERICAS}
    faltantes = obrigatorias - set(df.columns)
    if faltantes:
        raise ValueError(f"Colunas ausentes: {', '.join(sorted(faltantes))}")
    df[NUMERICAS] = df[NUMERICAS].apply(pd.to_numeric, errors="coerce")
    df = df.dropna(subset=["produto", "marca", "categoria", "loja", "preco"])
    if df.empty:
        raise ValueError("Não há produtos válidos para analisar.")
    if (df["preco"] < 0).any():
        raise ValueError("Preço não pode ser negativo.")
    if not df["avaliacao"].dropna().between(0, 5).all():
        raise ValueError("Avaliações devem estar entre 0 e 5.")

    por_produto = df.groupby("produto")["preco"].agg(
        preco_minimo_produto="min", preco_medio_produto="mean", preco_maximo_produto="max"
    )
    por_categoria = df.groupby("categoria").agg(
        preco_medio_categoria=("preco", "mean"),
        avaliacao_media_categoria=("avaliacao", "mean"),
    )
    df = df.join(por_produto, on="produto").join(por_categoria, on="categoria")
    df["diferenca_para_media_produto"] = df["preco"] - df["preco_medio_produto"]
    df["posicao_preco_produto"] = "Na faixa média"
    df.loc[df["preco"] == df["preco_minimo_produto"], "posicao_preco_produto"] = "Mais barato"
    df.loc[df["preco"] == df["preco_maximo_produto"], "posicao_preco_produto"] = "Mais caro"
    df["oportunidade_comercial"] = (
        (df["preco"] < df["preco_medio_produto"])
        & df["avaliacao"].notna()
        & (df["avaliacao"] >= df["avaliacao_media_categoria"])
    )
    df["avaliacao_interpretacao"] = "Qualidade percebida (avaliação); não é medida técnica comprovada"
    df.to_csv(OUT / "resultados_atividade_c.csv", index=False, encoding="utf-8-sig")

    resumo = (
        df.groupby("categoria", as_index=False)
        .agg(
            preco_medio=("preco", "mean"),
            avaliacao_media=("avaliacao", "mean"),
            produtos=("produto", "nunique"),
            ofertas=("preco", "count"),
        )
        .sort_values("preco_medio")
    )
    resumo.to_csv(OUT / "resumo_categorias_atividade_c.csv", index=False, encoding="utf-8-sig")

    fig, ax = plt.subplots(figsize=(9, 6))
    categorias = sorted(df["categoria"].unique())
    cmap = plt.get_cmap("tab10")
    for i, categoria in enumerate(categorias):
        grupo = df[(df["categoria"] == categoria) & df["avaliacao"].notna()]
        ax.scatter(
            grupo["preco"], grupo["avaliacao"],
            s=35 + grupo["quantidade_avaliacoes"].fillna(0).clip(upper=500) * 0.35,
            alpha=0.75, label=categoria, color=cmap(i),
            edgecolors="black", linewidths=0.4,
        )
        for _, row in grupo.iterrows():
            ax.annotate(row["produto"].split()[0], (row["preco"], row["avaliacao"]),
                        xytext=(3, 3), textcoords="offset points", fontsize=7)
    ax.set_title("Mapa competitivo: preço × qualidade percebida")
    ax.set_xlabel("Preço observado (R$)")
    ax.set_ylabel("Avaliação média dos consumidores (0–5)")
    ax.set_ylim(0, 5.2)
    ax.grid(alpha=0.25)
    ax.legend(title="Categoria")
    ax.text(
        0.01, 0.01, "Tamanho do ponto representa quantidade de avaliações (quando disponível).",
        transform=ax.transAxes, fontsize=8,
    )
    fig.tight_layout()
    fig.savefig(OUT / "mapa_competitivo.png", dpi=150)
    plt.close(fig)

    barato = df.loc[df["preco"].idxmin()]
    caro = df.loc[df["preco"].idxmax()]
    oportunidades = df[df["oportunidade_comercial"]]
    linhas = [
        "ATIVIDADE C — PESQUISA DE MERCADO E COMPETITIVIDADE",
        "AVISO: ofertas e avaliações são dados simulados para fins didáticos.",
        f"Foram analisadas {len(df)} ofertas, {df['produto'].nunique()} produtos e {df['categoria'].nunique()} categorias.",
        f"Preço médio geral: R$ {df['preco'].mean():.2f}. Menor oferta: {barato['produto']} / {barato['loja']} (R$ {barato['preco']:.2f}); maior: {caro['produto']} / {caro['loja']} (R$ {caro['preco']:.2f}).",
        "Oportunidade didática: ofertas abaixo da média do mesmo produto com avaliação igual ou superior à média da categoria.",
        f"Foram encontradas {len(oportunidades)} ofertas nessa condição.",
        "Avaliações representam qualidade percebida pelos consumidores, não qualidade técnica comprovada; número de avaliações e viés de seleção também influenciam a leitura.",
        "Limitações: amostra pequena, simulada, não representativa e sem validação de preço, disponibilidade, frete ou data.",
        "Não foi realizada coleta automática na internet. Em pesquisa futura, devem ser respeitados os termos de uso de cada site, a legislação aplicável e o robots.txt; este último orienta crawlers, mas não substitui autorização nem os termos do serviço.",
        "As oportunidades são hipóteses para investigação comercial, não recomendações conclusivas.",
    ]
    (OUT / "relatorio_atividade_c.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas[:6]))


if __name__ == "__main__":
    main()
