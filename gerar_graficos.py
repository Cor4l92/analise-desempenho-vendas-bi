"""Lê data/raw/sales_data.csv, confere os totais e gera docs/painel.png."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

RAIZ = Path(__file__).parent
AZUL, LARANJA, TINTA, CINZA = "#2563a8", "#e07a2f", "#1f2937", "#6b7280"


def reais(valor: float, casas: int = 2) -> str:
    return "R$ " + f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def carregar() -> pd.DataFrame:
    df = pd.read_csv(RAIZ / "data/raw/sales_data.csv", parse_dates=["Data_Venda"])
    diferenca = (df["Preco_Unitario"] * df["Quantidade"] - df["Total_Venda"]).abs().max()
    assert diferenca < 0.01, "Total_Venda não bate com preço x quantidade"
    return df


def barras(ax, serie: pd.Series, titulo: str) -> None:
    serie = serie.sort_values(ascending=False) / 1e6
    sns.barplot(x=serie.values, y=serie.index, color=AZUL, ax=ax)
    for i, v in enumerate(serie.values):
        ax.text(v - 0.05, i, f"{v:.2f}".replace(".", ","), va="center", ha="right", color="white", fontweight="bold")
    ax.set(title=titulo, xlabel="R$ milhões", ylabel="", xlim=(0, None))


def main() -> None:
    df = carregar()
    # O primeiro e o último mês estão incompletos e fariam a linha parecer uma queda.
    mensal = df.set_index("Data_Venda")["Total_Venda"].resample("MS").sum().iloc[1:-1] / 1e3
    por_categoria = df.groupby("Categoria")["Total_Venda"].sum()
    por_cidade = df.groupby("Cidade")["Total_Venda"].sum()

    sns.set_theme(style="whitegrid", rc={"axes.titleweight": "bold", "axes.titlelocation": "left", "text.color": TINTA})
    fig = plt.figure(figsize=(13, 8.6))
    grade = fig.add_gridspec(3, 2, height_ratios=[0.5, 2, 2], hspace=0.55, wspace=0.32)
    topo = fig.add_subplot(grade[0, :])
    topo.axis("off")
    cartoes = [("Total vendido", reais(df["Total_Venda"].sum())), ("Vendas", f"{len(df):,}".replace(",", ".")),
               ("Valor médio por venda", reais(df["Total_Venda"].mean())), ("Clientes", f"{df['ID_Cliente'].nunique():,}".replace(",", "."))]
    for x, (nome, valor) in zip((0, 0.36, 0.55, 0.85), cartoes):
        topo.text(x, 0.95, nome, fontsize=12, color=CINZA, transform=topo.transAxes)
        topo.text(x, 0.2, valor, fontsize=21, fontweight="bold", transform=topo.transAxes)
    barras(fig.add_subplot(grade[1, 0]), por_categoria, "Vendas por categoria")
    barras(fig.add_subplot(grade[1, 1]), por_cidade, "Vendas por cidade")
    linha = fig.add_subplot(grade[2, :])
    linha.plot(mensal.index, mensal.values, color=AZUL, marker="o", linewidth=2)
    linha.axhline(mensal.mean(), color=LARANJA, linestyle="--", linewidth=1.5)
    linha.text(mensal.index[-1], mensal.mean() * 0.72, "linha tracejada: média do período", color=LARANJA, ha="right", fontweight="bold")
    linha.set(title="Vendas por mês (só meses completos)", ylabel="R$ mil", xlabel="", ylim=(0, mensal.max() * 1.08))
    (RAIZ / "docs").mkdir(exist_ok=True)
    fig.savefig(RAIZ / "docs/painel.png", dpi=110, bbox_inches="tight", facecolor="white")

    print("Total:", reais(df["Total_Venda"].sum()), "| média mensal:", reais(mensal.mean() * 1e3, 0))
    print(por_categoria.sort_values(ascending=False).round(2).to_string())
    print("Maior mês:", mensal.idxmax().strftime("%m/%Y"), reais(mensal.max() * 1e3, 0), "| menor:", mensal.idxmin().strftime("%m/%Y"), reais(mensal.min() * 1e3, 0))
    print(mensal.groupby(mensal.index.month).mean().round(1).to_dict())


if __name__ == "__main__":
    main()
