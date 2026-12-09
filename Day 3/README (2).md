# Retrieval-Augmented Generation (RAG) – Customer Support Policy Assistant

A hands-on Jupyter Notebook demonstrating how Retrieval-Augmented Generation (RAG) can improve the accuracy and traceability of an AI customer-support assistant by retrieving relevant policy information before generating a response.

The notebook uses a fictional company, **AcmeCloud**, and a small set of customer-support policies to compare retrieval strategies, inspect the evidence supplied to an LLM, and evaluate how retrieval quality affects generated answers.

## Project Overview

A language model can produce fluent answers even when it has not been given the correct policy information. This project demonstrates a basic RAG workflow:

1. Store policy information as text.
2. Split the policy document into meaningful chunks.
3. Retrieve relevant chunks for a customer's question.
4. Add the retrieved passages to the model prompt.
5. Generate an answer grounded in the supplied evidence.
6. Inspect the retrieved passages and check whether the answer is supported.

The notebook also compares a response generated **without RAG** against responses generated with retrieved policy evidence.

## Objectives

- Understand the basic RAG pipeline.
- See why chunk boundaries matter when policies contain conditions, deadlines, and exceptions.
- Compare simple keyword-overlap retrieval with semantic vector retrieval.
- Use top-*k* retrieval to control how many passages are supplied to the LLM.
- Ground generated answers in retrieved policy excerpts.
- Identify unsupported claims and retrieval errors by checking the source passages.
- Understand why more retrieved context does not automatically produce a better answer.

## Technologies Used

| Technology / Library | Purpose |
|---|---|
| Python | Core implementation |
| Jupyter Notebook | Interactive development and experiments |
| PyTorch | Loading and running the language model |
| Hugging Face Transformers | Tokenizer and Qwen model inference |
| Sentence Transformers | Creating text embeddings |
| `all-MiniLM-L6-v2` | Semantic embedding model |
| Qwen 2.5 Instruct | Generating customer-support responses |
| NumPy-style vector operations | Cosine-similarity ranking using normalized embeddings |

## Models

- **LLM:** `Qwen/Qwen2.5-3B-Instruct` when a CUDA GPU is available; otherwise `Qwen/Qwen2.5-1.5B-Instruct`.
- **Embedding model:** `sentence-transformers/all-MiniLM-L6-v2`.

The notebook selects the Qwen model based on CUDA availability. It does not automatically retry with a different model if model loading fails.

## Dataset / Policy Knowledge Base

The notebook uses a small, manually defined fictional AcmeCloud policy document containing five policy sections:

| Policy ID | Topic | Main information |
|---|---|---|
| POL-01 | Duplicate Charges | Duplicate transaction refund conditions, 14-calendar-day reporting deadline, and 5-business-day refund timing |
| POL-02 | Standard Subscription Refunds | Subscription fees are generally non-refundable after a billing cycle starts, subject to stated exceptions |
| POL-03 | Account Lockouts & Login Codes | Account lock after five failed attempts and automatic expiry after 30 minutes |
| POL-04 | Downgrades & Plan Changes | Downgrade timing and no partial-month credits |
| POL-05 | Tax & VAT Adjustments | Tax credit note conditions and 30-day period |

These are demonstration policies included in the notebook, not real-world company policies.

## Workflow and Implementation

### 1. Load the language model

The notebook checks whether a CUDA-enabled GPU is available and loads the corresponding Qwen 2.5 Instruct model and tokenizer. The `ask_llm()` helper formats system and user messages using the model's chat template and generates responses with greedy decoding (`do_sample=False`).

### 2. Establish a no-RAG baseline

A customer ticket is sent directly to the LLM without policy excerpts. This provides a baseline for discussing what the model assumes and which claims lack supporting evidence.

### 3. Chunk the policy document

The notebook first demonstrates fixed-size chunking using 180-character segments. This can split a policy rule from its conditions or deadlines.

It then creates **section-aware chunks**, keeping each complete policy section together and assigning it a policy ID. This helps preserve the context needed to answer questions accurately.

### 4. Compare retrieval methods

Two retrieval approaches are implemented:

**Keyword-overlap retrieval**
- Converts text to lowercase and extracts terms with a regular expression.
- Removes a small set of common stop words.
- Counts unique words shared by the query and each policy chunk.
- Returns matching chunks ranked by overlap count.

This is a simple demonstration, not a BM25 implementation. It does not understand synonyms or paraphrases.

**Semantic vector retrieval**
- Encodes each policy chunk with `all-MiniLM-L6-v2`.
- Normalizes the embeddings.
- Encodes the customer query.
- Ranks chunks using the dot product of normalized embeddings (cosine similarity).

Semantic retrieval can identify related wording even when the query does not use the exact policy terms. However, a high similarity score does not guarantee that a passage is relevant or sufficient.

### 5. Generate grounded answers

The retrieved policy text is combined with the customer's ticket and passed to the LLM. The system prompt instructs the model to:
- Answer using only the supplied policy excerpts.
- Include relevant conditions.
- Cite policy IDs in square brackets.
- Say that the supplied policy does not specify when the evidence is insufficient.
- Avoid inventing procedures, timelines, or exceptions.

### 6. Experiment with TOP_K

The student exercise changes `TOP_K` to 1, 2, and optionally 3. It compares which policy sections are retrieved and how the generated answers change.

Set `SHOW_EVIDENCE = True` to print the full retrieved passages and manually audit the generated claims.

### 7. Compare the amount of context

The final experiment supplies all five policy sections and compares the answer with a smaller evidence set. The notebook emphasizes that more context is not always better and that a single run is not enough to prove that additional context caused an error.

## Sample Retrieval Observations

The saved notebook output shows the following example for `TOP_K = 1`:

| Customer ticket | Keyword retrieval | Vector retrieval |
|---|---|---|
| “I was charged twice. Can I get the duplicate charge refunded?” | POL-02 | POL-01 |
| “Two identical transactions hit my card yesterday. How do I get my money back?” | No keyword match | POL-01 |
| Account locked after five incorrect password attempts | POL-03 | POL-03 |

These observations illustrate that exact keyword overlap can miss paraphrased questions. In the first ticket, keyword retrieval selects POL-02, which mentions duplicate charges as an exception, while vector retrieval selects POL-01, the direct duplicate-charge policy.

The generated answers are examples from the notebook run. Model outputs can vary with hardware, model versions, and execution environment.

## Installation and Setup

### Requirements

- Python 3.10 or a compatible Python environment
- Jupyter Notebook or JupyterLab
- Internet access for downloading model files on the first run, unless the models are already cached
- A CUDA-enabled GPU is recommended for faster inference; CPU execution is supported by the notebook's model-selection logic but may be slow

### Install dependencies

Run the following in a notebook cell or terminal:

```bash
pip install torch transformers sentence-transformers accelerate
```

Install Jupyter if it is not already available:

```bash
pip install notebook
```

> Install a PyTorch build appropriate for your system and CUDA version if you plan to use a GPU. Refer to the official PyTorch installation instructions for the correct command.

### Run the notebook

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Install the dependencies.
4. Start Jupyter:

```bash
jupyter notebook
```

5. Open `sessions-3-rag-324198.ipynb`.
6. Run the notebook cells from top to bottom.
7. Allow the first run to download the required Hugging Face models.

The original notebook is configured for a Kaggle-style environment. If running elsewhere, ensure internet access is enabled for the initial model download and that the required packages are installed.

## Repository Structure

```text
.
├── README.md
└── sessions-3-rag-324198.ipynb
```

Keep the notebook filename in this structure, or update the instructions if you rename it.

## Key Learnings

- Chunking should preserve complete rules, conditions, deadlines, and exceptions.
- Fixed-character chunks can split related information across boundaries.
- Section-aware chunking can make policy passages more self-contained.
- Keyword overlap is easy to understand but misses synonyms and paraphrases.
- Embedding-based retrieval can improve semantic matching, but retrieved passages still need to be checked.
- The `TOP_K` value affects how much evidence reaches the language model.
- Grounding instructions and policy citations help make answers auditable, but citations must still be verified against the actual passage.
- RAG quality depends on both retrieval quality and the model's ability to use the retrieved evidence correctly.

## Limitations

- The knowledge base is a small, hard-coded fictional policy document.
- Keyword retrieval is a basic unique-word overlap method, not BM25.
- The notebook does not use a persistent vector database; embeddings are created in memory.
- Retrieval is evaluated with only three example customer tickets.
- Similarity scores are not proof that a retrieved passage supports an answer.
- The LLM may still produce unsupported details, so human review of evidence is important.
- Model loading and inference performance depend on available hardware and downloaded model files.

## Future Improvements

- Load policy documents from external PDF, DOCX, or text files.
- Add more customer questions and a larger evaluation dataset.
- Implement BM25 and compare it with keyword overlap and semantic retrieval.
- Experiment with hybrid retrieval (keyword + vector search).
- Add a persistent vector database such as FAISS or Chroma.
- Add reranking to improve the order of retrieved passages.
- Evaluate retrieval with metrics such as Precision@K and Recall@K.
- Add automated checks to verify that answer claims are supported by retrieved policy text.
- Build a simple web interface for customer-support question answering.

## How to Evaluate the Results

When testing a new `TOP_K` value, do not judge the result only by whether the answer sounds convincing. Check:

1. Was the correct policy retrieved?
2. Does the retrieved passage contain the rule needed to answer the question?
3. Were all conditions and deadlines preserved?
4. Does each policy citation point to evidence that supports the claim?
5. Did additional context help, make no difference, or introduce irrelevant information?

## Author

**Boopathi**

## License

No license is specified in the source notebook. Add a license file and update this section if you intend to distribute the project under a particular open-source license.
