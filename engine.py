from transformers import pipeline

class Analisador:
    def __init__(self, model="nlptown/bert-base-multilingual-uncased-sentiment"):
        # carregar o modelo (pode demorar na primeira vez)
        self.pipe = pipeline("sentiment-analysis", model=model)

    def analisar_texto(self, texto):
        if not texto or len(texto.strip()) == 0:
            return None
            
        saida = self.pipe(texto, truncation=True, max_length=512)[0]
        
        score = saida['score']
        label = saida['label']
        num_estrelas = int(label.split()[0])
        
        # lógica rápida de sentimento
        if num_estrelas <= 2:
            sent = "Ruim"
        elif num_estrelas == 3:
            sent = "Neutro"
        else:
            sent = "Bom"
            
        return {
            "sentimento": sent,
            "estrelas": num_estrelas,
            "confianca": score
        }
