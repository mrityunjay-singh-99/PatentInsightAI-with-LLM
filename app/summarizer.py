#summarizer.py
import logging
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_chroma import Chroma
from langchain_core.runnables import RunnableMap
from embedding import get_google_embedding_model

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# === Google Gemini LLM Loader ===============
def get_google_llm_model():
    return ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.3)

# === Chroma Vector Store Loader ==============
def load_chroma_vectorstore(persist_directory="chroma_db_google"):
    embedding_model = get_google_embedding_model()
    return Chroma(persist_directory=persist_directory, embedding_function=embedding_model)


# =========== Prompt Template ==================
def get_prompt_template():

    template = """
    You are an AI assistant that summarizes patent claims.

    Given the following UCID: **{ucid}**  
    and the corresponding claim text below, generate a concise English summary.

    Respond ONLY in the following JSON format:
    {{
    "ucid": "{ucid}",
    "summary": "<your concise summary of the claim>"
    }}

    Claim Text:
    {context}
    """
    return PromptTemplate.from_template(template)


# === RAG Chain Setup ====
def get_rag_chain(ucid: str):
    llm = get_google_llm_model()
    prompt = get_prompt_template()
    vectordb = load_chroma_vectorstore()
    docs = vectordb.similarity_search(query="", k= 100, filter = {"ucid": ucid})

    if not docs:
        raise ValueError(f"No documents found for UCID: {ucid}")

    logger.info("Found %d documents for UCID: %s", len(docs), ucid)

    # input text mapping using RunableMap.
    rag_input_doc = RunnableMap({
    "context": lambda _: "\n".join(doc.page_content for doc in docs),
    "ucid": lambda _: ucid 
    })

    # RAG pipeline
    chain = (
        rag_input_doc
        | prompt
        | llm
        | StrOutputParser()
        | (lambda summary: {"ucid": ucid, "summary": summary})
    )
    return chain

# ==== Patent Knowledgebase Query =======
def query_patent_knowledgebase(ucid: str) -> str:
    rag_chain = get_rag_chain(ucid)   
    return rag_chain.invoke({})  


# =====-- Summarize by UCID --========
def summarize_by_ucid(ucid: str) -> str:
    """
    Main callable function for app.py or CLI.
    """
    try:
        response = query_patent_knowledgebase(ucid)
        return response.get("summary", f"No summary key returned for UCID: {ucid}")

    except Exception as e:
        logger.error("Error during summarization for UCID: %s — %s", ucid, e)
        return f"Failed to summarize UCID: {ucid}"

