import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

data_path = os.path.join(os.path.dirname(__file__), '../data/finance_sample.txt')
EMBED_MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
model = SentenceTransformer(EMBED_MODEL)

# 读入知识并分段（段落粒度）
def get_knowledge_chunks():
    with open(data_path, encoding='utf8') as f:
        text = f.read()
    return [c for c in text.split('\n') if c.strip()]

# 构建/加载向量库
def get_vector_store():
    id2chunk = {}
    chunks = get_knowledge_chunks()
    vecs = []
    for idx, chunk in enumerate(chunks):
        vecs.append(model.encode([chunk])[0])
        id2chunk[idx] = chunk
    mat = np.vstack(vecs).astype('float32')
    index = faiss.IndexFlatL2(mat.shape[1])
    index.add(mat)
    return index, id2chunk
