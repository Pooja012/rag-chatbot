# Documentation Helper (RAG Chatbot)

A chatbot that answers questions only from your documents. It cites its sources and says "I don't know" when the answer isn't there.

![Demo](screenshot.png) ![Refusal example](screenshot-refusal.png)

## How it works

1. **Ingest** (`ingest.py`): splits Markdown files by heading and stores them as embeddings in ChromaDB.
2. **Retrieve** (`rag.py`): finds the chunks closest in meaning to the question.
3. **Generate** (`rag.py`): sends those chunks to an LLM with the instruction to answer only from them.
4. **Interface** (`app.py`): a Streamlit chat page.

## Setup

```bash
git clone https://github.com/Pooja012/rag-chatbot.git
cd rag-chatbot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API key.

## Add documents

Put `.md` or `.txt` files in `data/`. Example using the Pydantic docs (MIT licensed):

```bash
git clone --depth 1 https://github.com/pydantic/pydantic.git temp_pydantic
```

Copy `temp_pydantic/docs/concepts` into `data/pydantic/concepts`, then run:

```bash
python ingest.py
streamlit run app.py
```

## Example questions

- What is a BaseModel?
- How do I make a field optional?
- How do I deploy Django to AWS? → "I don't know based on the documents."

## Tech stack

Python, Streamlit, ChromaDB, sentence-transformers, an OpenAI-compatible LLM API (Groq).

## What I learned

I learned how easily small naming mismatches — a typo in a config variable, a wrong variable in a print statement — can break a pipeline in ways that are confusing to debug from the traceback alone. I also learned the importance of keeping real API keys out of version control: GitHub's push protection caught a Groq key I'd accidentally left in .env.example.txt, which taught me to always use placeholder values in example files.

## The parts you need to edit

1. `Pooja012`: your GitHub username. It appears in the clone URL. Replace the whole placeholder, including the `<<` and `>>`.
2. **Screenshot lines**: these only work if `screenshot.png` and `screenshot-refusal.png` are in the project root with exactly those names. If you skipped the screenshots, delete those two lines. A broken image looks worse than none.
3. **File names**: check that `rag.py`, `ingest.py` and `app.py` match your real file names. Change the README if yours differ.
4. **LLM provider**: name the one you actually use in the Tech stack line.
5. **What I learned**: write this in your own words. Recruiters read this section, and it should be true for you. For example:

   > I learned that splitting documents by heading keeps related text together and gives better retrieval than fixed-size chunks. My first version only indexed `test.txt` because ingestion still read `.txt` files, so I learned to check the index contents when answers look wrong. I also learned to instruct the model to refuse when the context doesn't have the answer, rather than letting it guess.

   That example matches what happened in your project, so you can reword it.


