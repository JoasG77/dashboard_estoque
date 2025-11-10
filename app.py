import streamlit as st
import pandas as pd
import os
import numpy as np
import plotly.express as px


st.set_page_config(page_title="Dashboard de Controle de Estoque", layout="wide")
st.title("📦 Dashboard de Controle de Estoque")

caminho_produtos = "FCD_produtos.csv"
caminho_estoque = "FCD_estoque.csv"

if not os.path.exists(caminho_produtos) or not os.path.exists(caminho_estoque):
    st.error("❌ Um ou ambos os arquivos ('FCD_produtos.csv', 'FCD_estoque.csv') não foram encontrados.")
    st.stop()

produtos_df = pd.read_csv(caminho_produtos)
estoque_df = pd.read_csv(caminho_estoque)

def to_float_safe(col):
    """Converte para float, ignora erros e vírgulas."""
    return (
        pd.to_numeric(
            col.astype(str).str.replace(",", ".", regex=False),
            errors="coerce"
        )
        .fillna(0)
    )

for col in ["preco_unitario", "custo_unitario", "estoque_inicial", "peso_kg"]:
    if col in produtos_df.columns:
        produtos_df[col] = to_float_safe(produtos_df[col])

for col in ["quantidade_estoque", "estoque_minimo"]:
    if col in estoque_df.columns:
        estoque_df[col] = to_float_safe(estoque_df[col])

df = pd.merge(produtos_df, estoque_df, on="produto_id", how="left")

df["diferenca"] = df["quantidade_estoque"] - df["estoque_minimo"]
df["status"] = df["diferenca"].apply(lambda x: "Abaixo do Mínimo" if x < 0 else "OK")
df["valor_total_item"] = df["quantidade_estoque"] * df["preco_unitario"]

st.sidebar.header("🎯 Filtros Avançados")

categoria = st.sidebar.selectbox(
    "Categoria:", ["Todas"] + sorted(df["categoria"].dropna().unique().tolist())
)
marca = st.sidebar.selectbox(
    "Marca:", ["Todas"] + sorted(df["marca"].dropna().unique().tolist())
)
localizacao = st.sidebar.selectbox(
    "Localização:", ["Todas"] + sorted(df["localizacao"].dropna().unique().tolist())
)
status = st.sidebar.selectbox(
    "Status do Estoque:", ["Todos"] + sorted(df["status"].dropna().unique().tolist())
)

df_filtrado = df.copy()

if categoria != "Todas":
    df_filtrado = df_filtrado[df_filtrado["categoria"] == categoria]
if marca != "Todas":
    df_filtrado = df_filtrado[df_filtrado["marca"] == marca]
if localizacao != "Todas":
    df_filtrado = df_filtrado[df_filtrado["localizacao"] == localizacao]
if status != "Todos":
    df_filtrado = df_filtrado[df_filtrado["status"] == status]


total_produtos = len(df_filtrado)
abaixo_minimo = df_filtrado[df_filtrado["diferenca"] < 0]
total_abaixo = len(abaixo_minimo)
valor_total = df_filtrado["valor_total_item"].sum()
percent_abaixo = (total_abaixo / total_produtos * 100) if total_produtos > 0 else 0

st.markdown("### 📊 Visão Geral do Estoque")

col1, col2, col3, col4 = st.columns(4)
col1.metric("📦 Total de Produtos", total_produtos)
col2.metric("⚠️ Produtos Abaixo do Mínimo", total_abaixo)
col3.metric("💰 Valor Total do Estoque", f"R$ {valor_total:,.2f}")
col4.metric("📉 % em Alerta", f"{percent_abaixo:.1f}%")

st.divider()

abas = st.tabs(["🏠 Detalhamento Geral", "⚠️ Alertas", "📊 Análises", "📋 Tabela de Produtos"])

with abas[0]:
    st.header("🏠 Detalhamento Geral do Estoque")

    if not df_filtrado.empty:
        graf_cat = df_filtrado.groupby("categoria")["quantidade_estoque"].sum().reset_index()
        fig_cat = px.bar(graf_cat, x="categoria", y="quantidade_estoque", title="Estoque por Categoria")
        st.plotly_chart(fig_cat, use_container_width=True)

        graf_valor = df_filtrado.groupby("marca")["valor_total_item"].sum().reset_index()
        fig_valor = px.pie(graf_valor, names="marca", values="valor_total_item", title="Distribuição de Valor por Marca")
        st.plotly_chart(fig_valor, use_container_width=True)
    else:
        st.info("Nenhum dado disponível para exibir os gráficos.")


with abas[1]:
    st.header("⚠️ Produtos com Estoque Abaixo do Mínimo")

    if total_abaixo == 0:
        st.success("✅ Nenhum produto está abaixo do estoque mínimo!")
    else:
        st.warning(f"🚨 {total_abaixo} produtos estão abaixo do mínimo!")
        st.dataframe(
            abaixo_minimo[
                ["produto_nome", "categoria", "marca", "quantidade_estoque", "estoque_minimo", "localizacao"]
            ],
            use_container_width=True,
            hide_index=True,
        )

        fig_alerta = px.bar(
            abaixo_minimo,
            x="produto_nome",
            y="quantidade_estoque",
            color="categoria",
            title="Produtos com Estoque Crítico",
        )
        st.plotly_chart(fig_alerta, use_container_width=True)


with abas[2]:
    st.header("📈 Análises de Estoque")

    if not df_filtrado.empty:
        top_valiosos = (
            df_filtrado.groupby("produto_nome")["valor_total_item"].sum().reset_index().nlargest(10, "valor_total_item")
        )
        fig_top = px.bar(top_valiosos, x="produto_nome", y="valor_total_item", title="Top 10 Produtos por Valor Total")
        st.plotly_chart(fig_top, use_container_width=True)

        cat_valor = (
            df_filtrado.groupby("categoria")["valor_total_item"].sum().reset_index().sort_values("valor_total_item", ascending=False)
        )
        fig_cat_valor = px.bar(cat_valor, x="categoria", y="valor_total_item", title="Valor Total por Categoria")
        st.plotly_chart(fig_cat_valor, use_container_width=True)

        marcas_qtd = (
            df_filtrado.groupby("marca")["produto_id"].nunique().reset_index().sort_values("produto_id", ascending=False)
        )
        fig_marca = px.bar(marcas_qtd, x="marca", y="produto_id", title="Quantidade de Produtos por Marca")
        st.plotly_chart(fig_marca, use_container_width=True)
    else:
        st.info("Nenhum dado disponível para exibir análises.")

with abas[3]:
    st.header("📋 Tabela de Produtos")

    if not df_filtrado.empty:
        df_filtrado["alerta"] = df_filtrado["diferenca"].apply(lambda x: "⚠️" if x < 0 else "✅")

        tabela = df_filtrado[
            [
                "produto_id",
                "produto_nome",
                "categoria",
                "marca",
                "quantidade_estoque",
                "estoque_minimo",
                "diferenca",
                "alerta",
                "preco_unitario",
                "valor_total_item",
                "localizacao",
            ]
        ]

        tabela["preco_unitario"] = tabela["preco_unitario"].apply(lambda x: f"R$ {x:,.2f}")
        tabela["valor_total_item"] = tabela["valor_total_item"].apply(lambda x: f"R$ {x:,.2f}")

        st.dataframe(tabela, use_container_width=True, hide_index=True)
    else:
        st.info("Nenhum produto encontrado com os filtros aplicados.")

st.sidebar.subheader("💾 Exportar Dados")
if st.sidebar.button("Exportar CSV Filtrado"):
    df_filtrado.to_csv("estoque_filtrado.csv", index=False)
    st.sidebar.success("Arquivo 'estoque_filtrado.csv' exportado com sucesso!")
