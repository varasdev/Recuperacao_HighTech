"""Atividade A: análise ilustrativa de exposição ocupacional à automação."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "dados" / "atividade_a.csv"
OUT = ROOT / "resultados"
LIMITES = (33, 66)


def classificar_exposicao(valor):
    if pd.isna(valor):
        return "Sem dado"
    if valor <= LIMITES[0]:
        return "Baixa"
    if valor <= LIMITES[1]:
        return "Média"
    return "Alta"


def main():
    OUT.mkdir(exist_ok=True)
    df = pd.read_csv(CSV_PATH)
    obrigatorias = {"setor", "ocupacao", "indice_exposicao_automacao"}
    faltantes = obrigatorias - set(df.columns)
    if faltantes:
        raise ValueError(f"Colunas ausentes: {', '.join(sorted(faltantes))}")

    df["indice_exposicao_automacao"] = pd.to_numeric(
        df["indice_exposicao_automacao"], errors="coerce"
    )
    df = df.dropna(subset=["setor", "ocupacao", "indice_exposicao_automacao"])
    if df.empty:
        raise ValueError("Não há linhas válidas para analisar.")
    if not df["indice_exposicao_automacao"].between(0, 100).all():
        raise ValueError("O índice deve estar entre 0 e 100.")

    df["classificacao"] = df["indice_exposicao_automacao"].map(classificar_exposicao)
    setores = (
        df.groupby("setor", as_index=False)
        .agg(
            media_exposicao=("indice_exposicao_automacao", "mean"),
            ocupacoes_analisadas=("ocupacao", "count"),
        )
        .sort_values("media_exposicao", ascending=False)
    )
    setores["classificacao"] = setores["media_exposicao"].map(classificar_exposicao)
    setores.to_csv(OUT / "resultados_atividade_a.csv", index=False, encoding="utf-8-sig")

    fig, ax = plt.subplots(figsize=(9, 5.5))
    colors = setores["media_exposicao"].map(
        lambda x: "#3a9d5d" if x <= 33 else "#e0a52b" if x <= 66 else "#d9534f"
    )
    bars = ax.bar(setores["setor"], setores["media_exposicao"], color=colors)
    ax.set_title("Exposição média ilustrativa à automação por setor")
    ax.set_xlabel("Setor econômico")
    ax.set_ylabel("Índice médio (0–100)")
    ax.set_ylim(0, 100)
    ax.tick_params(axis="x", rotation=20)
    ax.grid(axis="y", alpha=0.25)
    for bar, value in zip(bars, setores["media_exposicao"]):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 1, f"{value:.1f}", ha="center")
    ax.legend(handles=[
        plt.Rectangle((0, 0), 1, 1, color="#3a9d5d", label="Baixa (≤33)"),
        plt.Rectangle((0, 0), 1, 1, color="#e0a52b", label="Média (34–66)"),
        plt.Rectangle((0, 0), 1, 1, color="#d9534f", label="Alta (>66)"),
    ], title="Faixas didáticas")
    fig.tight_layout()
    fig.savefig(OUT / "grafico_atividade_a.png", dpi=150)
    plt.close(fig)

    top = setores.iloc[0]
    texto = [
        "ATIVIDADE A — EMPREGO E TECNOLOGIA NO BRASIL",
        "AVISO: base inteiramente simulada para fins didáticos; não representa estatística oficial.",
        f"O arquivo contém {len(df)} ocupações válidas em {df['setor'].nunique()} setores.",
        f"Maior média observada nesta amostra: {top['setor']} ({top['media_exposicao']:.1f}/100; {top['classificacao'].lower()}).",
        "A classificação usa faixas didáticas: baixa (0–33), média (acima de 33 até 66) e alta (acima de 66).",
        "Interpretação: os valores permitem praticar agrupamento e visualização, mas não medem risco real de desemprego. Exposição de tarefas à tecnologia não equivale automaticamente à eliminação de ocupações.",
        "Referências teóricas para contextualização: IBGE (estatísticas de trabalho e ocupação); IPEA (estudos sobre automação e mercado de trabalho); OIT (efeitos de tecnologias sobre tarefas e empregos); World Economic Forum (tendências de competências e trabalho).",
        "Consulte as referências indicadas no README; os resultados deste exercício não foram extraídos dessas instituições.",
    ]
    (OUT / "relatorio_atividade_a.txt").write_text("\n".join(texto) + "\n", encoding="utf-8")
    print("\n".join(texto[:5]))


if __name__ == "__main__":
    main()
