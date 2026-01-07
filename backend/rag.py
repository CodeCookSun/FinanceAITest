import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import requests
from db import get_vector_store, get_knowledge_chunks

EMBED_MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
model = SentenceTransformer(EMBED_MODEL)

# 初始化向量库
index, id2chunk = get_vector_store()

SILICONFLOW_API_KEY = "sk-xkooefasyoyqtwqjyrdjeqdqpzffftiafvabuyqksygpacnn"
SILICONFLOW_API_URL = "https://api.siliconflow.cn/v1/chat/completions"

def embed_text(text):
    return model.encode([text])[0]

def retrieve(query, top_k=3):
    vec = embed_text(query)
    D, I = index.search(np.array([vec]).astype("float32"), top_k)
    return [id2chunk[i] for i in I[0] if i in id2chunk]

def call_llm(query, context):
    prompt = f"你是一个金融助手，以下是金融知识：\n{context}\n请根据上面内容回答问题：{query}。如无相关内容请如实说明。"
    headers = {
        "Authorization": f"Bearer {SILICONFLOW_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "deepseek-chat",  # 假设用 deepseek-chat，需根据实际API模型名称调整
        "messages": [
            {"role": "system", "content": "你是专业金融问答机器人。"},
            {"role": "user", "content": prompt}
        ]
    }
    resp = requests.post(SILICONFLOW_API_URL, headers=headers, json=data)
    resp.raise_for_status()
    return resp.json()['choices'][0]['message']['content'].strip()

def answer_question(question):
    context = "\n".join(retrieve(question))
    return call_llm(question, context)
