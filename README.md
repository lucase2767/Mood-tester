# 🧠 Analisador de Sentimento com HuggingFace

Projeto simples feito com Python e Streamlit para estudar a facilidade de rodar um modelo de IA em um programa de exemplo simples. Usando um modelo multilingue, o trabalho do modelo é dar uma nota de 1 a 5 estrelas de acordo com o que você escrever.

### Breve explicação

O programa utiliza um modelo do tipo **Transformer**, que se especializa em analisar o contexto de um dado, não só o dado em si. Em outras palavras, é uma versão mais inteligente de um modelo de ML (Machine Learning).

Compreendendo como funciona na teoria:
1. Ele quebra seu texto em pedacinhos.
2. Ele tenta entender o peso emocional de cada parte.
3. No final, ele retorna uma nota e o quanto ele acha que acertou (confiança).

Eu quis fazer um programa como esse para aprender na prática como um modelo transformer funciona, e como utilizar e treinar um modelo simples. Utilizar python foi uma ótima escolha para esse projeto por causa das bibliotecas disponíveis. A escrita de código é mínima (o que foi uma surpresa).

---

### Como rodar:

1. **Ative o ambiente virtual:**
   ```bash
   # Para o Windows
   .\.venv\Scripts\activate
   ```

2. **Instale o que precisa:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ligue a IA:**
   ```bash
   streamlit run app.py
   ```

---
**Notas:** 
- O modelo tem uns 700MB, então a primeira vez demora um pouco para baixar. Depois ele fica em cache.
- Fixei as versões no requirements para que atualizações no Hugging Face não quebrem o programa.
- Se o texto for gigante, eu trunco ele para não ultrapassar o limite do modelo.
