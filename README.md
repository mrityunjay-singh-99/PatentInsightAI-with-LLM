# Patent Claim Summarizer API

This project is a RESTful API built with FastAPI that summarizes patent claims using a Large Language Model (LLM) such as openAI, GeminiAI, Mistral, LlaMa via LangChain.

---

## Use Case

Given a UCID (Unique Claim Identifier), the API will:
- Lookup associated claims from a JSON dataset.
- Group and retrieve claims based on UCID prefix[it's present in data inside in family_members keys].
- Use an LLM to generate a concise summary.
- Return the summary in a clean JSON response.

---

## Input Format

Each patent document is stored in JSON format like:

```json
[
  {
    "ucid": "US1234567A1-CLM-00001",
    "claim_text": "A robotic arm control system using neural signals..."
  },
  {
    "ucid": "US1234567A1-CLM-00002",
    "claim_text": "The system of claim 1, further comprising signal filtering..."
  }
]

## Project Structure
patent_check_summarizer/
│
├── app/                          # application files
│   ├── __init__.py
│   ├── app.py                    # FastAPI app with endpoints  
│   ├── summarizer.py             # Summarization logic using LangChain + Google GenAI
│   ├── batch_ingest.py           # Loads and ingests patent JSON files into ChromaDB
│   ├── data_loader.py            # files loader 
│   ├── data_preprocess.py        # preprocess all the flies based on ucid and claims
│   ├──embedding.py               # Embedding setup with Google Generative AI
│
├── patent_jsons/                 # Raw data folder (patent data)
│   └── example_patent.json
│   └── example_patent.json       # Patent JSON files
│   └──example_patent.json
│
├── .env                          # Environment variables.
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker setup             
├── README.md                     # Project documentation.


## How to run app
First run batch_ingest.py : python batch_ingest.py
then app.py : uvicorn app:app --reload

## FastAPI-based RESTful API
GET / – Health check endpoint.
GET /summarize?ucid=... – Triggers LLM-based summarization of claims.

## Generate Claim Summary
GET /summarize?ucid=WO-1998013759-A1

## Output Fromat
```json
[
{
"ucid":"US-5978887-A",
"summary":"```json\n{\n  \"ucid\": \"US-5978887-A\",\n  \"summary\": \"The patent describes a cache memory with two interleaved RAM arrays, each accessed by multiplexers and a decoder.  The arrays are interleaved such that cells alternate between first and second ways, starting with different ways in each array.  The multiplexers output selected contents simultaneously, optionally with sense amplifiers and further multiplexers for CPU register files or external interfaces.  The design allows for simultaneous access to portions of datawords in different ways.\"\n}\n```"}
]
