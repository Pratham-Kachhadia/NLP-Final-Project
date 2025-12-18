import spacy
import benepar

class ProbabilisticParser:
    def __init__(self):
        print("Loading spaCy and Benepar parser...")
        self.nlp = spacy.load("en_core_web_sm")
        
        try:
            self.nlp.add_pipe("benepar", config={"model": "benepar_en3"})
        except Exception as e:
            print(f"⚠ Error loading benepar: {e}")
            print("Downloading benepar_en3 model...")
            benepar.download("benepar_en3")
            self.nlp.add_pipe("benepar", config={"model": "benepar_en3"})
        
        print("✓ Parser loaded successfully")

    def parse(self, sentence):
        try:
            doc = self.nlp(sentence)
            if len(list(doc.sents)) == 0:
                return "", -999.0
            
            sent = list(doc.sents)[0]
            tree = sent._.parse_string
            score = sent._.parse_score
            return tree, score
        except Exception as e:
            return "", -999.0
