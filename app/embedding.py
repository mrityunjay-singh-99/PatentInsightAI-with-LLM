#embedding.py
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()

def get_google_embedding_model():
    """
    Initializes and returns the Google Generative AI embedding model.
    if we need we add dffferent embedding model but we GoogleGenerativeAIEmbeddings.
    """
    return GoogleGenerativeAIEmbeddings(model="models/embedding-001")

def store_claims_in_chroma(claims, ucid, persist_directory="chroma_db_google"):
    """
    Stores a list of patent claims into Chroma vector database using Google embeddings.
    
    Args:
        claims [list]: List of text claims.
        ucid [str]: Patent UCID to tag as metadata .
        persist_directory [str]: Directory to persist Chroma DB.
    """
    embedding_model = get_google_embedding_model()
    
    vectordb = Chroma.from_texts(
        texts=claims,
        embedding=embedding_model,
        metadatas=[{"ucid": ucid} for _ in claims],
        persist_directory=persist_directory
    )

    vectordb.persist()
    print(f" Stored {len(claims)} claims in ChromaDB under UCID: {ucid}")
