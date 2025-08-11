# batch_ingest.py
import os
from embedding import store_claims_in_chroma
from data_preprocess import extract_ucid_and_raw_claims, extract_claim_text_from_xml

def ingest_patents(folder_path):
    """
    Ingest all patent-JSON files from the data folder and store them in Chroma DB.
    """
    extracted_data = extract_ucid_and_raw_claims(folder_path)

    for patent in extracted_data:
        ucid = patent["ucid"]
        raw_claims = patent["claims"]
        cleaned_claims = extract_claim_text_from_xml(raw_claims)

        if cleaned_claims:
            store_claims_in_chroma(cleaned_claims, ucid)

    print("Batch ingestion complete succefully.")

def ingest_all_patents():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folder_path = os.path.join(base_dir, "patent_jsons")
    os.makedirs(folder_path, exist_ok=True) 
    ingest_patents(folder_path)


if __name__ == "__main__":
    ingest_all_patents ()