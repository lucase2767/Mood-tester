import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from engine import Analisador

st.set_page_config(page_title="Sentimento AI")

@st.cache_resource
def get_model():
    # loading em cache para acelerar
    return Analisador()

def start():
    st.title("🧠 O que as pessoas tão sentindo?")
    st.write("Escreva, por exemplo, o que achou de um filme, como ten sido o seu dia, etc.")

    ia = get_model()

    txt = st.text_area("Seu texto aqui:", height=150, placeholder="Ex: amei o produto, nota 10!")

    if st.button("Analisar"):
        if txt.strip():
            res = ia.analisar_texto(txt)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Resultado:")
                st.write(f"Sentimento: **{res['sentimento']}**")
                st.write(f"Estrelas: {'⭐' * res['estrelas']}")
                st.write(f"Score: {res['confianca']:.2f}")

            with col2:
                fig, ax = plt.subplots(figsize=(3, 1))
                ax.barh(["Confiança"], [res['confianca']], color="skyblue")
                ax.set_xlim(0, 1)
                st.pyplot(fig)
        else:
            st.error("Escreve algo")

if __name__ == "__main__":
    start()
