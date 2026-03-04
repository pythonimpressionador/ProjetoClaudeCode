import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import date

st.set_page_config(page_title="Dashboard Ações Brasileiras 2025", layout="wide")
st.title("Dashboard de Ações Brasileiras 2025")
st.markdown("Acompanhe a performance de **PETR4**, **ITUB4** e **VALE3** ao longo de 2025.")

TICKERS = {"PETR4": "PETR4.SA", "ITUB4": "ITUB4.SA", "VALE3": "VALE3.SA"}
COLORS = {"PETR4": "#ef553b", "ITUB4": "#636efa", "VALE3": "#00cc96"}
START = "2025-01-01"
END = date.today().isoformat()


@st.cache_data(ttl=3600)
def load_data():
    frames = {}
    for name, ticker in TICKERS.items():
        df = yf.download(ticker, start=START, end=END, auto_adjust=True, progress=False)
        if not df.empty:
            frames[name] = df
    return frames


with st.spinner("Buscando dados..."):
    data = load_data()

if not data:
    st.error("Não foi possível carregar os dados. Verifique sua conexão.")
    st.stop()

# --- Gráfico 1: Preço de Fechamento ---
st.subheader("Preço de Fechamento (R$)")
fig1 = go.Figure()
for name, df in data.items():
    close = df["Close"].squeeze()
    fig1.add_trace(go.Scatter(
        x=close.index, y=close.values,
        name=name, line=dict(color=COLORS[name], width=2)
    ))
fig1.update_layout(
    xaxis_title="Data", yaxis_title="Preço (R$)",
    hovermode="x unified", legend=dict(orientation="h", y=1.1),
    margin=dict(l=0, r=0, t=30, b=0)
)
st.plotly_chart(fig1, use_container_width=True)

# --- Gráfico 2: Performance Acumulada ---
st.subheader("Performance Acumulada (%) desde 01/01/2025")
fig2 = go.Figure()
for name, df in data.items():
    close = df["Close"].squeeze().dropna()
    perf = (close / close.iloc[0] - 1) * 100
    fig2.add_trace(go.Scatter(
        x=perf.index, y=perf.values,
        name=name, line=dict(color=COLORS[name], width=2)
    ))
fig2.add_hline(y=0, line_dash="dot", line_color="gray")
fig2.update_layout(
    xaxis_title="Data", yaxis_title="Retorno (%)",
    hovermode="x unified", legend=dict(orientation="h", y=1.1),
    margin=dict(l=0, r=0, t=30, b=0)
)
st.plotly_chart(fig2, use_container_width=True)

# --- Gráfico 3: Volume Negociado Mensal ---
st.subheader("Volume Negociado Mensal")
fig3 = go.Figure()
for name, df in data.items():
    vol = df["Volume"].squeeze()
    monthly = vol.resample("ME").sum()
    fig3.add_trace(go.Bar(
        x=monthly.index, y=monthly.values,
        name=name, marker_color=COLORS[name], opacity=0.8
    ))
fig3.update_layout(
    barmode="group", xaxis_title="Mês", yaxis_title="Volume",
    legend=dict(orientation="h", y=1.1),
    margin=dict(l=0, r=0, t=30, b=0)
)
st.plotly_chart(fig3, use_container_width=True)

# --- Tabela de Resumo ---
st.subheader("Resumo do Período")
rows = []
for name, df in data.items():
    close = df["Close"].squeeze().dropna()
    rows.append({
        "Ativo": name,
        "Preço Atual (R$)": f"{close.iloc[-1]:.2f}",
        "Máxima (R$)": f"{close.max():.2f}",
        "Mínima (R$)": f"{close.min():.2f}",
        "Variação Total (%)": f"{(close.iloc[-1] / close.iloc[0] - 1) * 100:.2f}%",
    })
st.dataframe(pd.DataFrame(rows).set_index("Ativo"), use_container_width=True)

st.caption(f"Dados via Yahoo Finance · Atualizado em {date.today().strftime('%d/%m/%Y')}")
