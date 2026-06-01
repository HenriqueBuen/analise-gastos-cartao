import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

AZUL      = "#003087"
LARANJA   = "#FF6B00"
CINZA     = "#CCCCCC"
CORES_CAT = ["#003087", "#FF6B00", "#0066CC", "#FF9933",
             "#00509E", "#FFC266", "#66A3D2", "#FFD9A6"]

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor":   "#f9f9f9",
    "axes.grid":        True,
    "grid.alpha":       0.35,
    "font.family":      "sans-serif",
    "axes.spines.top":  False,
    "axes.spines.right":False,
})

def gerar_transacoes(n=5_000, seed=7):
    rng = np.random.default_rng(seed)

    categorias = {
        "Alimentação":   0.28,
        "Transporte":    0.18,
        "Lazer":         0.15,
        "Saúde":         0.10,
        "Educação":      0.07,
        "Vestuário":     0.08,
        "Supermercado":  0.09,
        "Outros":        0.05,
    }

    estabelecimentos = {
        "Alimentação":  ["iFood", "Rappi", "Restaurante Bom Sabor", "Padaria Central", "Lanchonete Top"],
        "Transporte":   ["Uber", "99", "Posto Shell", "Posto BR", "Estacionamento City"],
        "Lazer":        ["Netflix", "Spotify", "Cinema Cinemark", "Bar do Zé", "Shopping Iguatemi"],
        "Saúde":        ["Farmácia Pague Menos", "Drogasil", "Clínica Bem Estar", "Lab Saúde"],
        "Educação":     ["Udemy", "Coursera", "Livraria Cultura", "Papelaria Escolar"],
        "Vestuário":    ["Renner", "C&A", "Zara", "Riachuelo"],
        "Supermercado": ["Pão de Açúcar", "Extra", "Carrefour", "Mercado Municipal"],
        "Outros":       ["Amazon", "Americanas", "Magalu", "Serviço Avulso"],
    }

    tickets_medios = {
        "Alimentação":   45,  "Transporte": 35,  "Lazer":        80,
        "Saúde":        120,  "Educação":   60,  "Vestuário":   150,
        "Supermercado": 200,  "Outros":     90,
    }

    cidades = ["São Paulo", "Campinas", "São Bernardo", "Guarulhos", "Osasco"]

    cats = rng.choice(list(categorias.keys()), size=n,
                      p=list(categorias.values()))

    datas = pd.to_datetime("2024-01-01") + pd.to_timedelta(
        rng.integers(0, 365, n), unit="D"
    ) + pd.to_timedelta(rng.integers(6, 23, n), unit="h")

    valores = np.array([
        max(5, rng.normal(tickets_medios[c], tickets_medios[c] * 0.4))
        for c in cats
    ]).round(2)

    estabs = [
        rng.choice(estabelecimentos[c]) for c in cats
    ]

    df = pd.DataFrame({
        "transacao_id":    range(1, n + 1),
        "data":            datas,
        "categoria":       cats,
        "estabelecimento": estabs,
        "valor":           valores,
        "parcelado":       rng.choice(["Sim", "Não"], n, p=[0.25, 0.75]),
        "cidade":          rng.choice(cidades, n),
    })

    df = df.sort_values("data").reset_index(drop=True)
    return df

print("=" * 60)
print("  ANÁLISE DE GASTOS COM CARTÃO DE CRÉDITO")
print("=" * 60)

df = gerar_transacoes()

df["mes"]          = df["data"].dt.month
df["mes_nome"]     = df["data"].dt.strftime("%b")
df["dia_semana"]   = df["data"].dt.day_name()
df["hora"]         = df["data"].dt.hour
df["mes_ano"]      = df["data"].dt.to_period("M")

print(f"\n📦 {len(df):,} transações carregadas")
print(f"📅 Período: {df['data'].min().date()} → {df['data'].max().date()}")
print(f"💰 Gasto total: R$ {df['valor'].sum():,.2f}")
print(f"📊 Ticket médio: R$ {df['valor'].mean():.2f}")
print(f"\nPrimeiras linhas:\n{df[['data','categoria','estabelecimento','valor','parcelado']].head(5).to_string(index=False)}")

print("\n" + "=" * 60)
print("  INSIGHTS POR CATEGORIA")
print("=" * 60)

por_categoria = (
    df.groupby("categoria")["valor"]
    .agg(total="sum", quantidade="count", ticket_medio="mean")
    .sort_values("total", ascending=False)
)
por_categoria["participacao_pct"] = (por_categoria["total"] / por_categoria["total"].sum() * 100).round(1)

print("\n📊 Gastos por categoria:")
print(por_categoria.round(2).to_string())

top2 = por_categoria.index[:2].tolist()
top2_pct = por_categoria.loc[top2, "participacao_pct"].sum()
print(f"\n💡 '{top2[0]}' e '{top2[1]}' juntas representam {top2_pct:.0f}% dos gastos totais.")

print("\n" + "=" * 60)
print("  PARCELADO vs À VISTA")
print("=" * 60)

parc = df.groupby("parcelado")["valor"].agg(["mean", "count", "sum"]).round(2)
parc.columns = ["ticket_medio", "quantidade", "total"]
print(parc.to_string())

ticket_parc  = parc.loc["Sim", "ticket_medio"]
ticket_avista = parc.loc["Não", "ticket_medio"]
print(f"\n💡 Ticket médio parcelado é {ticket_parc/ticket_avista:.1f}x maior que à vista.")

print("\n" + "=" * 60)
print("  PADRÃO TEMPORAL")
print("=" * 60)

ordem_dias = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
nomes_pt   = ["Segunda","Terça","Quarta","Quinta","Sexta","Sábado","Domingo"]
mapa_dias  = dict(zip(ordem_dias, nomes_pt))

por_dia = (
    df.groupby("dia_semana")["valor"]
    .agg(total="sum", qtd="count")
    .reindex(ordem_dias)
)
por_dia.index = nomes_pt

print("\n📅 Gastos por dia da semana:")
print(por_dia.round(2).to_string())

fds_pct = (por_dia.loc[["Sábado","Domingo"], "total"].sum() / por_dia["total"].sum() * 100)
print(f"\n💡 Fim de semana concentra {fds_pct:.1f}% do total gasto.")

print("\n" + "=" * 60)
print("  DETECÇÃO DE ANOMALIAS (REGRA: Z-SCORE > 2.5)")
print("=" * 60)

df["z_score"] = (df["valor"] - df["valor"].mean()) / df["valor"].std()
anomalias = df[df["z_score"] > 2.5].sort_values("valor", ascending=False)

print(f"\n⚠️  {len(anomalias)} transações com valor muito acima da média:")
print(anomalias[["data","categoria","estabelecimento","valor"]].head(10).to_string(index=False))

fig, axes = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle("Análise de Gastos com Cartão de Crédito", fontsize=15, fontweight="bold", color=AZUL, y=1.01)

ax = axes[0, 0]
dados = por_categoria.sort_values("total")
bars = ax.barh(dados.index, dados["total"], color=AZUL, edgecolor="white")
ax.set_title("Total Gasto por Categoria (R$)", fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x/1000:.0f}k"))
for bar, val in zip(bars, dados["total"]):
    ax.text(bar.get_width() + 200, bar.get_y() + bar.get_height() / 2,
            f"R${val:,.0f}", va="center", fontsize=8.5)

ax = axes[0, 1]
mensal = df.groupby("mes")["valor"].sum()
ax.plot(mensal.index, mensal.values, color=AZUL, linewidth=2.5, marker="o", markersize=5)
ax.fill_between(mensal.index, mensal.values, alpha=0.12, color=AZUL)
ax.set_title("Evolução dos Gastos por Mês", fontweight="bold")
ax.set_xlabel("Mês")
ax.set_ylabel("Total (R$)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x/1000:.0f}k"))
ax.set_xticks(range(1, 13))
ax.set_xticklabels(["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"], fontsize=8)

ax = axes[1, 0]
piv = df.pivot_table(index="categoria", columns="parcelado", values="valor", aggfunc="sum").fillna(0)
piv = piv.sort_values("Não", ascending=True)
x = range(len(piv))
ax.barh([i + 0.2 for i in x], piv["Sim"],  height=0.4, label="Parcelado", color=LARANJA)
ax.barh([i - 0.2 for i in x], piv["Não"],  height=0.4, label="À vista",   color=AZUL)
ax.set_yticks(list(x))
ax.set_yticklabels(piv.index, fontsize=8.5)
ax.set_title("Parcelado vs À Vista por Categoria", fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x/1000:.0f}k"))
ax.legend(fontsize=9)

ax = axes[1, 1]
por_hora = df.groupby("hora")["valor"].sum()
ax.bar(por_hora.index, por_hora.values, color=AZUL, edgecolor="white", alpha=0.85)
ax.set_title("Gastos por Horário do Dia", fontweight="bold")
ax.set_xlabel("Hora")
ax.set_ylabel("Total (R$)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x/1000:.0f}k"))
ax.axvspan(11.5, 13.5, alpha=0.08, color=LARANJA, label="Almoço")
ax.axvspan(18.5, 21.5, alpha=0.08, color="green",  label="Jantar/Noite")
ax.legend(fontsize=8)

plt.tight_layout()
plt.savefig("gastos_cartao.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n✅ Gráfico salvo como 'gastos_cartao.png'")

print("\n" + "=" * 60)
print("  ANÁLISE CONCLUÍDA ✅")
print("  Consulte também o arquivo consultas.sql para os")
print("  mesmos insights escritos em SQL.")
print("=" * 60)
