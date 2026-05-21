from sentence_transformers import SentenceTransformer

def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

def create_embeddings(model, data):
    return model.encode(data, show_progress_bar=True)