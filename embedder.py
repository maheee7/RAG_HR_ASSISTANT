from sentence_transformers import SentenceTransformer
from typing import List

# Load embedding model (runs locally)
model = SentenceTransformer('all-MiniLM-L6-v2')  # 384-dimension vectors


def embed_chunks(chunks: List[str]) -> List[List[float]]:
    """Embeds chunks using SentenceTransformers."""
    
    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        show_progress_bar=True
    )
    
    return embeddings.tolist()


def embed_user_query(query: str) -> List[float]:
    """Embeds a user query using SentenceTransformers."""
    
    embedding = model.encode(
        query,
        convert_to_numpy=True
    )
    
    return embedding.tolist()


#     from openai import OpenAI
# from dotenv import load_dotenv
# import os
# from typing import List

# # Load environment variables from .env file
# load_dotenv()   
# # Initialize OpenAI client

# client = OpenAI(api_key=os.getenv("GROK_API_KEY"),base_url="https://api.groq.com/openai/v1")
# EMBEDDING_MODEL = "text-embedding-3-large"  # 1024-dimension vectors


# def embed_chunks(chunks: List[str]) -> List[List[float]]:
#     """Embeds chunks using OpenAI's embedding model."""
#     embeddings = []
#     for chunk in chunks:
#         response = client.embeddings.create(
#             input=chunk,
#             model=EMBEDDING_MODEL
#         )
#         embeddings.append(response.data[0].embedding)

#     return embeddings


# def embed_User_query(query: str) -> List[float]:
#     """Embeds a user query using OpenAI's embedding model."""
#     response = client.embeddings.create(
#         input=query,
#         model=EMBEDDING_MODEL
#     )
#     return response.data[0].embedding






