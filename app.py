import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Dashboard de Estoque", layout="wide")

st.title("📦 Sistema de Controle de Estoque")
st.markdown("Gerencie e visualize o estoque de produtos de forma simples e prática.")

caminho_csv = "estoque.csv"

if os.path.exists(caminho_csv):
    estoque_df = pd.read_csv(caminho_csv)
else:
    estoque_df = pd.DataFrame(columns=["Produto", "Categoria", "Quantidade", "Preço", "Estoque Mínimo"])

if "estoque" not in st.session_state:
    st.session_state["estoque"] = estoque_df


st.sidebar.header("➕ Adicionar novo produto")

with st.sidebar.form("adicionar_produto"):
    nome = st.text_input("Nome do produto")
    categoria = st.text_input("Categoria")
    quantidade = st.number_input("Quantidade", min_value=0, step=1)
    preco = st.number_input("Preço (R$)", min_value=0.0, step=0.01)
    estoque_minimo = st.number_input("Estoque Mínimo", min_value=0, step=1)
    adicionar = st.form_submit_button("Adicionar")

    if adicionar:
        if nome:
            novo = pd.DataFrame([[nome, categoria, quantidade, preco, estoque_minimo]],
                                columns=["Produto", "Categoria", "Quantidade", "Preço", "Estoque Mínimo"])
            st.session_state["estoque"] = pd.concat([st.session_state["estoque"], novo], ignore_index=True)
            st.session_state["estoque"].to_csv(caminho_csv, index=False)  # salva automaticamente
            st.success(f"✅ Produto '{nome}' adicionado com sucesso!")
        else:
            st.warning("Por favor, insira o nome do produto.")


st.sidebar.header("🔎 Filtrar produtos")
categorias = ["Todas"] + st.session_state["estoque"]["Categoria"].dropna().unique().tolist()
categoria_filtro = st.sidebar.selectbox("Categoria", categorias)

if categoria_filtro != "Todas":
    df_filtrado = st.session_state["estoque"][st.session_state["estoque"]["Categoria"] == categoria_filtro]
else:
    df_filtrado = st.session_state["estoque"]


st.subheader("📊 Estoque Atual")

if len(df_filtrado) > 0:
    st.dataframe(df_filtrado, use_container_width=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total de produtos", len(df_filtrado))
    with col2:
        st.metric("Itens em estoque", int(df_filtrado["Quantidade"].sum()))
    with col3:
        valor_total = (df_filtrado["Quantidade"] * df_filtrado["Preço"]).sum()
        st.metric("Valor total em estoque (R$)", f"{valor_total:,.2f}")

    st.subheader("📊 Estoque Atual vs Estoque Mínimo")
    chart_data = df_filtrado.melt(
        id_vars=["Produto"],
        value_vars=["Quantidade", "Estoque Mínimo"],
        var_name="Tipo",
        value_name="Qtd"
    )

    fig = px.bar(
        chart_data,
        x="Produto",
        y="Qtd",
        color="Tipo",
        barmode="group",
        text="Qtd"
    )
    fig.update_layout(xaxis_title="Produto", yaxis_title="Quantidade", width=900)
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Nenhum produto cadastrado para a categoria selecionada.")


st.sidebar.subheader("💾 Exportar dados")
if st.sidebar.button("Exportar para CSV"):
    st.session_state["estoque"].to_csv("estoque.csv", index=False)
    st.sidebar.success("Arquivo 'estoque.csv' salvo com sucesso!")

st.sidebar.header("📁 Importar CSV (em desenvolvimento)")
st.sidebar.info("Funcionalidade futura para importar produtos de CSV ou adicionar novos componentes.")
