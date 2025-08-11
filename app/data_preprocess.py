#data_preprocess.py
import re
from typing import List, Dict
from data_loader import load_patent_data_from_folder

def extract_ucid_and_raw_claims(folder_path: str) -> List[Dict[str, List[str]]]:
    """
    Loads patents from a folder and extracts UCID and raw XML claim strings.

    Returns:
        List of dictionaries: [{"ucid": str, "claims": [str, str, ...]}, ...and more.]
    """
    raw_data = load_patent_data_from_folder(folder_path)

    extracted_data = [
        {
            "ucid": patent.get("family_members", [{}])[0].get("ucid", "UNKNOWN"),
            "claims": [
                claim.get("paragraph_markup", "")
                for claim in patent.get("claims", [{}])[0].get("claims", [])
            ]
        }
        for patent in raw_data
    ]

    return extracted_data


def extract_claim_text_from_xml(claims: List[str]) -> List[str]:
    """
    Extracts clean text from XML-based <claim-text>...</claim-text> tags.

    Args:
        claims (List[str]): Raw XML claim strings.

    Returns:
        List[str]: Cleaned text claims .
    """
    cleaned_text = []
    for xml_str in claims:
        match = re.findall(r'<claim-text>(.*?)</claim-text>', xml_str)
        if match:
            claim_text = " ".join(match)
            claim_text = re.sub(r'<.*?>', '', claim_text).strip()
            cleaned_text.append(claim_text)
    return cleaned_text
