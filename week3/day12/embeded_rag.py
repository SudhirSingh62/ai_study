import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer
import numpy as np 


model = SentenceTransformer('all-MiniLM-L6-v2')
text = "machine learning is fun!!"

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

# t1 = "there are total 28 paid leaves in the year"
# t2 = "there is 28 vacation this year" -> 0.56

# t1 = "there are total 28 paid leaves in the year"
# t2 = "i love my mother and father" -> 0.04

t1 = "there are total 28 paid leaves in the year"
t2 = "i have buggati and ferrari"


embeding1 = model.encode(t1)
embeding2 = model.encode(t2)
print(cosine_similarity(embeding1, embeding2))


# embedding = model.encode(text)
# print("Embedding shape:", embedding.shape)
# print("Embedding vector:", embedding[:10])



