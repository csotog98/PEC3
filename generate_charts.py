import pandas as pd
import plotly.express as px

# carga y limpieza
df = pd.read_csv("hotel_bookings.csv")

df = df[df["adults"] < 5].copy()
df["children"] = df["children"].fillna(0)
df = df[(df["children"] < 5) & (df["babies"] < 5)]
df = df[(df["adr"] > 0) & (df["adr"] < 1000)]
df = df[
    ((df["stays_in_week_nights"] + df["stays_in_weekend_nights"]) > 0)
    & ((df["adults"] + df["children"] + df["babies"]) > 0)
]

# normalizacion de codigos de pais x el script de R
df["country"] = df["country"].astype(str).replace({"CN": "CHN", "TMP": "TLS", "NULL": None, "nan": None})
df["origen"] = df["country"].apply(
    lambda c: "Portugal" if c == "PRT" else ("Internacional" if pd.notna(c) else "Sin dato")
)
df["cancelada_txt"] = df["is_canceled"].map({0: "No cancelada", 1: "Cancelada"})


# Grafico 1
g1_data = (
    df[df["origen"] != "Sin dato"]
    .groupby(["origen", "cancelada_txt"])
    .size()
    .reset_index(name="reservas")
)
g1_tot = g1_data.groupby("origen")["reservas"].transform("sum")
g1_data["pct"] = (g1_data["reservas"] / g1_tot) * 100

fig1 = px.bar(
    g1_data,
    x="origen",
    y="pct",
    color="cancelada_txt",
    text=g1_data["pct"].round(1).astype(str) + "%",
    custom_data=["origen", "cancelada_txt", "pct", "reservas"],
    color_discrete_map={"No cancelada": "#4c78a8", "Cancelada": "#e45756"},
    title="Tasa de cancelacion: Portugal vs. Internacional",
    labels={"origen": "Origen del huesped", "pct": "Porcentaje (%)", "cancelada_txt": "Estado"},
)
fig1.update_layout(barmode="stack", template="plotly_white", yaxis_range=[0, 100])
fig1.update_traces(
    textposition="inside",
    hovertemplate=(
        "Origen: %{customdata[0]}<br>"
        "Estado: %{customdata[1]}<br>"
        "Porcentaje: %{customdata[2]:.1f}%<br>"
        "Reservas: %{customdata[3]:,}<extra></extra>"
    ),
)
fig1.write_html("cancelaciones_local_vs_int.html", config={"displayModeBar": False})


# Grafico 2
country_counts = df["country"].value_counts()
top_countries = country_counts[country_counts >= 1000].index
df_top = df[df["country"].isin(top_countries)].copy()

g2_data = (
    df_top.groupby("country")
    .agg(reservas=("is_canceled", "count"), tasa_cancelacion=("is_canceled", "mean"))
    .reset_index()
)
g2_data["tasa_pct"] = g2_data["tasa_cancelacion"] * 100
g2_data = g2_data.sort_values("tasa_pct", ascending=False)

fig2 = px.bar(
    g2_data,
    x="country",
    y="tasa_pct",
    color="tasa_pct",
    color_continuous_scale="Reds",
    custom_data=["country", "tasa_pct", "reservas"],
    text=g2_data["tasa_pct"].round(1).astype(str) + "%",
    title="Tasa de cancelacion por pais de origen (al menos 1.000 reservas)",
    labels={"country": "Pais (ISO-3)", "tasa_pct": "Cancelacion (%)"},
)
fig2.update_layout(template="plotly_white", coloraxis_showscale=False)
fig2.update_traces(
    textposition="outside",
    hovertemplate=(
        "Pais: %{customdata[0]}<br>"
        "Cancelacion: %{customdata[1]:.1f}%<br>"
        "Reservas: %{customdata[2]:,}<extra></extra>"
    ),
)
fig2.write_html("cancelaciones_top_paises.html", config={"displayModeBar": False})


# Grafico 3
g3_data = (
    df[df["origen"] != "Sin dato"]
    .groupby(["hotel", "origen"])
    .agg(reservas=("is_canceled", "count"), tasa_cancelacion=("is_canceled", "mean"))
    .reset_index()
)
g3_data["tasa_pct"] = g3_data["tasa_cancelacion"] * 100

fig3 = px.bar(
    g3_data,
    x="hotel",
    y="tasa_pct",
    color="origen",
    barmode="group",
    text=g3_data["tasa_pct"].round(1).astype(str) + "%",
    custom_data=["hotel", "origen", "tasa_pct", "reservas"],
    color_discrete_map={"Portugal": "#e45756", "Internacional": "#4c78a8"},
    title="Tasa de cancelacion por tipo de hotel y origen",
    labels={"hotel": "Tipo de hotel", "tasa_pct": "Cancelacion (%)", "origen": "Origen"},
)
fig3.update_layout(template="plotly_white", yaxis_range=[0, 100])
fig3.update_traces(
    textposition="outside",
    hovertemplate=(
        "Hotel: %{customdata[0]}<br>"
        "Origen: %{customdata[1]}<br>"
        "Cancelacion: %{customdata[2]:.1f}%<br>"
        "Reservas: %{customdata[3]:,}<extra></extra>"
    ),
)
fig3.write_html("cancelaciones_hotel_origen.html", config={"displayModeBar": False})


# Grafico 4
df_lt = df[df["origen"] != "Sin dato"].copy()
df_lt["tramo_antelacion"] = pd.cut(
    df_lt["lead_time"],
    bins=[-1, 7, 30, 90, 180, 1000],
    labels=["0-7 dias", "8-30 dias", "31-90 dias", "91-180 dias", ">180 dias"],
)
g4_data = (
    df_lt.groupby(["tramo_antelacion", "origen"], observed=False)
    .agg(reservas=("is_canceled", "count"), tasa_cancelacion=("is_canceled", "mean"))
    .reset_index()
)
g4_data["tasa_pct"] = g4_data["tasa_cancelacion"] * 100

fig4 = px.line(
    g4_data,
    x="tramo_antelacion",
    y="tasa_pct",
    color="origen",
    markers=True,
    custom_data=["tramo_antelacion", "origen", "tasa_pct", "reservas"],
    color_discrete_map={"Portugal": "#e45756", "Internacional": "#4c78a8"},
    title="Evolucion de la cancelacion segun dias de antelacion (lead_time)",
    labels={"tramo_antelacion": "Antelacion de la reserva", "tasa_pct": "Cancelacion (%)", "origen": "Origen"},
)
fig4.update_layout(template="plotly_white", yaxis_range=[0, 100])
fig4.update_traces(
    hovertemplate=(
        "Antelacion: %{customdata[0]}<br>"
        "Origen: %{customdata[1]}<br>"
        "Cancelacion: %{customdata[2]:.1f}%<br>"
        "Reservas: %{customdata[3]:,}<extra></extra>"
    ),
)
fig4.write_html("cancelaciones_lead_time.html", config={"displayModeBar": False})


# Grafico 5
seg_counts = df["market_segment"].value_counts()
top_segments = seg_counts[seg_counts >= 1000].index
g5_data = (
    df[df["market_segment"].isin(top_segments)]
    .groupby(["market_segment", "hotel"])
    .agg(reservas=("is_canceled", "count"), tasa_cancelacion=("is_canceled", "mean"))
    .reset_index()
)
g5_data["tasa_pct"] = g5_data["tasa_cancelacion"] * 100
orden_seg = (
    g5_data.groupby("market_segment")["tasa_pct"]
    .mean()
    .sort_values(ascending=True)
    .index.tolist()
)

fig5 = px.bar(
    g5_data,
    x="tasa_pct",
    y="market_segment",
    color="hotel",
    barmode="group",
    orientation="h",
    category_orders={"market_segment": orden_seg},
    text=g5_data["tasa_pct"].round(1).astype(str) + "%",
    custom_data=["market_segment", "hotel", "tasa_pct", "reservas"],
    color_discrete_map={"City Hotel": "#e45756", "Resort Hotel": "#2ca09c"},
    title="Cancelacion por segmento de mercado (al menos 1.000 reservas)",
    labels={"market_segment": "Segmento", "tasa_pct": "Cancelacion (%)", "hotel": "Hotel"},
)
fig5.update_layout(template="plotly_white", xaxis_range=[0, 100])
fig5.update_traces(
    textposition="outside",
    hovertemplate=(
        "Segmento: %{customdata[0]}<br>"
        "Hotel: %{customdata[1]}<br>"
        "Cancelacion: %{customdata[2]:.1f}%<br>"
        "Reservas: %{customdata[3]:,}<extra></extra>"
    ),
)
fig5.write_html("cancelaciones_segmento.html", config={"displayModeBar": False})


# Grafico 6
g6_data = df[["hotel", "cancelada_txt", "lead_time"]].dropna().copy()
g6_stats = (
    g6_data.groupby(["hotel", "cancelada_txt"])["lead_time"]
    .agg(reservas="count", mediana="median")
    .reset_index()
)
g6_data = g6_data.merge(g6_stats, on=["hotel", "cancelada_txt"], how="left")

fig6 = px.box(
    g6_data,
    x="cancelada_txt",
    y="lead_time",
    color="hotel",
    points=False,
    custom_data=["hotel", "cancelada_txt", "mediana", "reservas"],
    color_discrete_map={"City Hotel": "#e45756", "Resort Hotel": "#2ca09c"},
    title="Antelacion de reserva (lead_time) segun cancelacion",
    labels={"cancelada_txt": "Estado de la reserva", "lead_time": "Dias de antelacion", "hotel": "Hotel"},
)
fig6.update_layout(template="plotly_white", yaxis_range=[0, 420])
fig6.update_traces(
    hovertemplate=(
        "Hotel: %{customdata[0]}<br>"
        "Estado: %{customdata[1]}<br>"
        "Mediana: %{customdata[2]:.0f} dias<br>"
        "Reservas: %{customdata[3]:,}<extra></extra>"
    ),
)
fig6.write_html("boxplot_lead_time.html", config={"displayModeBar": False})
