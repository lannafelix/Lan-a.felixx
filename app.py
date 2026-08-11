import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Lana Félix — Mídia Kit",
    page_icon="🔴",
    layout="wide",
)

# remove o espaçamento padrão do Streamlit pra o HTML ocupar a tela toda
st.markdown(
    """
    <style>
        .block-container {padding: 0 !important; max-width: 100% !important;}
        header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

with open("lana-felix-midia-kit.html", "r", encoding="utf-8") as f:
    html = f.read()

components.html(html, height=3200, scrolling=True)
