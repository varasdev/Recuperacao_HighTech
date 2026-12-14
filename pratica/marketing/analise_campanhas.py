"""Atividade B: métricas de campanhas e dashboard local."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "dados" / "atividade_b.csv"
OUT = ROOT / "resultados"
NUMERICAS = ["impressoes", "cliques", "investimento", "conversoes", "receita"]


def dividir(numerador, denominador):
    """Divisão vetorizada: divisores zero/ausentes produzem zero, sem infinito."""
    resultado = numerador.div(denominador.where(denominador.ne(0)))
    return resultado.fillna(0).replace([float("inf"), -float("inf")], 0)


def main():
    OUT.mkdir(exist_ok=True)
    df = pd.read_csv(CSV_PATH)
    obrigatorias = {"canal", *NUMERICAS}
    faltantes = obrigatorias - set(df.columns)
    if faltantes:
        raise ValueError(f"Colunas ausentes: {', '.join(sorted(faltantes))}")
    ausentes = int(df[NUMERICAS].isna().sum().sum())
    df[NUMERICAS] = df[NUMERICAS].apply(pd.to_numeric, errors="coerce").fillna(0)
    df["canal"] = df["canal"].fillna("Canal não informado")

    # Métricas por canal: somam-se numeradores e denominadores antes da divisão.
    dados = df.groupby("canal", as_index=False)[NUMERICAS].sum()
    dados["CTR"] = dividir(dados["cliques"], dados["impressoes"]) * 100
    dados["CPC"] = dividir(dados["investimento"], dados["cliques"])
    dados["CPA"] = dividir(dados["investimento"], dados["conversoes"])
    dados["taxa_conversao"] = dividir(dados["conversoes"], dados["cliques"]) * 100
    dados["ROAS"] = dividir(dados["receita"], dados["investimento"])
    dados["ROI"] = dividir(dados["receita"] - dados["investimento"], dados["investimento"]) * 100
    dados["recomendacao"] = dados["ROAS"].map(
        lambda x: "Elegível para ampliar teste" if x > 1 else "Manter/rever antes de ampliar"
    )
    dados = dados.sort_values(["ROAS", "ROI"], ascending=False)
    dados.to_csv(OUT / "resultados_atividade_b.csv", index=False, encoding="utf-8-sig")

    ranking = dados[["canal", "ROAS", "ROI", "CPA", "CTR", "recomendacao"]].copy()
    ranking.insert(0, "posicao", range(1, len(ranking) + 1))
    ranking.to_csv(OUT / "ranking_marketing.csv", index=False, encoding="utf-8-sig")

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    charts = [
        ("ROAS", "ROAS (receita / investimento)", "ROAS"),
        ("CTR", "CTR (%)", "CTR (%)"),
        ("CPA", "Custo por aquisição (R$)", "CPA (R$)"),
        ("ROI", "ROI (%)", "ROI (%)"),
    ]
    for ax, (col, title, ylabel) in zip(axes.flat, charts):
        ordered = dados.sort_values(col, ascending=False)
        bars = ax.bar(ordered["canal"], ordered[col], color="#3977a8")
        ax.set_title(title)
        ax.set_xlabel("Canal")
        ax.set_ylabel(ylabel)
        ax.tick_params(axis="x", rotation=30)
        ax.grid(axis="y", alpha=0.2)
        for bar, value in zip(bars, ordered[col]):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f"{value:.2f}",
                    ha="center", va="bottom", fontsize=8)
    fig.suptitle("Dashboard de desempenho de marketing — dados ilustrativos")
    fig.tight_layout()
    fig.savefig(OUT / "dashboard_marketing.png", dpi=150)
    plt.close(fig)

    eligible = dados[dados["ROAS"] > 1]
    recommendation = (
        f"Priorizar testes graduais nos canais com ROAS acima de 1: {', '.join(eligible['canal'])}. "
        "A ordem considera ROAS e ROI; validar volume, margem, atribuição e sazonalidade antes de mover verba."
        if not eligible.empty
        else "Nenhum canal superou ROAS 1 nesta amostra; não ampliar verba sem revisar oferta, mensuração e custos."
    )
    texto = [
        "ATIVIDADE B — MARKETING DIGITAL E BUSINESS",
        "AVISO: dados simulados, sem relação com campanhas reais.",
        f"Foram analisados {len(dados)} canais; {ausentes} valores ausentes foram tratados como zero.",
        "CTR = cliques/impressões; CPC = investimento/cliques; CPA = investimento/conversões; taxa de conversão = conversões/cliques; ROAS = receita/investimento; ROI = (receita-investimento)/investimento.",
        "Divisões por zero ou denominadores ausentes retornam zero para evitar infinito/erro; isso significa ausência de taxa calculável, não desempenho necessariamente nulo.",
        f"Canal com maior ROAS: {dados.iloc[0]['canal']} ({dados.iloc[0]['ROAS']:.2f}).",
        f"Recomendação: {recommendation}",
        "A recomendação é apenas didática: ROAS não substitui margem de contribuição nem análise de incrementabilidade.",
    ]
    (OUT / "relatorio_atividade_b.txt").write_text("\n".join(texto) + "\n", encoding="utf-8")
    print("\n".join(texto[:6]))


if __name__ == "__main__":
    main()
