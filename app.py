import streamlit as st
import pandas as pd
import os

# Configuração da Página
st.set_page_config(page_title="GamePriority Manager", layout="wide")

# Nome do arquivo para salvar os dados
DB_FILE = "meus_jogos.csv"

# Função para carregar dados
def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    return pd.DataFrame(columns=["Título", "Plataforma", "Status", "Prioridade"])

# Função para salvar dados
def save_data(df):
    df.to_csv(DB_FILE, index=False)

# Inicialização do estado
if 'df_jogos' not in st.session_state:
    st.session_state.df_jogos = load_data()

# --- INTERFACE ---
st.title("🕹️ Meu Backlog de Jogos")

# Sidebar para adicionar novos jogos
with st.sidebar:
    st.header("➕ Adicionar Novo Jogo")
    titulo = st.text_input("Título do Jogo")
    plataforma = st.selectbox("Plataforma", ["PC", "PS5", "Xbox", "Switch", "Outros"])
    status = st.selectbox("Status", ["Para Comprar", "No Backlog (Já tenho)", "Jogando", "Concluído"])
    prioridade = st.slider("Prioridade (1 = Baixa, 5 = Urgente)", 1, 5, 3)
    
    if st.button("Salvar Jogo"):
        novo_jogo = pd.DataFrame([[titulo, plataforma, status, prioridade]], 
                                 columns=["Título", "Plataforma", "Status", "Prioridade"])
        st.session_state.df_jogos = pd.concat([st.session_state.df_jogos, novo_jogo], ignore_index=True)
        save_data(st.session_state.df_jogos)
        st.success("Jogo adicionado!")

# --- VISUALIZAÇÃO ---
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("📋 Minha Lista Ordem de Prioridade")
    
    # Ordenação automática por Prioridade (Maior para Menor)
    df_sorted = st.session_state.df_jogos.sort_values(by="Prioridade", ascending=False)
    
    if not df_sorted.empty:
        # Estilizando a tabela para facilitar a leitura
        st.dataframe(df_sorted, use_container_width=True, hide_index=True)
        
        if st.button("🗑️ Limpar Lista"):
            st.session_state.df_jogos = pd.DataFrame(columns=["Título", "Plataforma", "Status", "Prioridade"])
            save_data(st.session_state.df_jogos)
            st.rerun()
    else:
        st.info("Sua lista está vazia. Adicione um jogo na barra lateral!")

with col2:
    st.subheader("📊 Estatísticas")
    total = len(st.session_state.df_jogos)
    st.metric("Total de Jogos", total)
    
    if total > 0:
        concluidos = len(st.session_state.df_jogos[st.session_state.df_jogos['Status'] == "Concluído"])
        st.progress(concluidos / total if total > 0 else 0, text=f"{concluidos} concluídos")