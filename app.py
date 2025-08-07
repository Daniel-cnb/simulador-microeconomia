import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# --- 1. Título e Introdução ---
st.title("💡 Simulador Interativo de Restrição Orçamentária")
st.write(
    "Explore como sua renda e os preços dos produtos definem suas possibilidades de consumo. "
    "Esta ferramenta visualiza o conceito fundamental da microeconomia que mostra a fronteira do que você pode comprar. [cite: 274, 275]"
)

# --- 2. Controles Interativos na Barra Lateral ---
st.sidebar.header("🔧 Painel de Controle")
renda = st.sidebar.slider(
    "Renda Mensal (R$)", min_value=500, max_value=5000, value=1000, step=100
)
preco_x = st.sidebar.slider(
    "Preço do Bem X (ex: Experiências)", min_value=10, max_value=200, value=50, step=5
)
preco_y = st.sidebar.slider(
    "Preço do Bem Y (ex: Bens Materiais)", min_value=5, max_value=100, value=25, step=5
)

# --- 3. Cálculos Microeconômicos ---
# Calcula a quantidade máxima que pode ser comprada de cada bem (interceptos)
max_x = renda / preco_x
max_y = renda / preco_y

# Calcula o custo de oportunidade
# Quantas unidades de Y devem ser sacrificadas por uma unidade de X
custo_oportunidade_x = preco_x / preco_y

# --- 4. Visualização (Gráfico) ---
st.header("📊 Sua Fronteira de Possibilidades de Consumo")

fig, ax = plt.subplots(figsize=(8, 6))

# Plota a reta orçamentária
ax.plot([0, max_x], [max_y, 0], label="Reta Orçamentária", color="blue", lw=2.5)

# Preenche a área de possibilidades
ax.fill_between([0, max_x], [max_y, 0], alpha=0.1, color="blue")

# Configurações do gráfico
ax.set_xlim(0, max_x * 1.1 + 1)
ax.set_ylim(0, max_y * 1.1 + 1)
ax.set_xlabel("Quantidade de Bem X (Experiências)")
ax.set_ylabel("Quantidade de Bem Y (Bens Materiais)")
ax.set_title("Gráfico da Restrição Orçamentária")
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend()

# Exibe o gráfico no Streamlit
st.pyplot(fig)

# --- 5. Exibição de Informações-Chave ---
st.header("🔍 Análise dos Resultados")
col1, col2, col3 = st.columns(3)

col1.metric(label="Máximo de Bem X que pode comprar", value=f"{max_x:.1f} un.")
col2.metric(label="Máximo de Bem Y que pode comprar", value=f"{max_y:.1f} un.")

st.info(
    f"**Custo de Oportunidade:** Para obter 1 unidade a mais de 'Bem X (Experiências)', "
    f"você precisa abrir mão de **{custo_oportunidade_x:.2f}** unidades de 'Bem Y (Bens Materiais)'. "
)

# Para rodar o app, salve o código como app.py e execute no terminal:
# streamlit run app.py