# AI & LLM Training Exercises

This repository contains the completed exercises and outputs for **Day 01** (Environment Setup, Groq API, and Local Ollama) and **Day 02** (Support-Ticket Classifier Evaluation).

---

## Folder Structure

```text
├── DAY-01/
│   ├── .venv/               # Python virtual environment
│   ├── groq/                # Groq API Python scripts and outputs
│   ├── ollama/              # Local Ollama CLI & REST API outputs
│   └── venv_setup.txt       # Original virtual environment setup instructions
│
├── DAY-02/
│   ├── tickets.json         # 5 labeled fictional support tickets
│   ├── compare.py           # Zero-shot vs. Few-shot comparison script
│   ├── compare_output.txt   # Output and routing scores from compare.py
│   ├── json_test.py         # Strict JSON template evaluation script
│   ├── jsonTest_output.txt  # Output and valid JSON score from json_test.py
│   └── submission.txt       # Final summary of prompts, scores, and limitations
│
|── DAY-03/
|    └── RAG.ipynb            # Retrieval-Augmented Generation (RAG) notebook
│
└── DAY-04/
    └── mcp.ipynb            # Tool Calling & Model Context Protocol (MCP) notebook

---

## DAY-01: Environment Setup, Groq & Ollama

### 1. Virtual Environment Setup (macOS)
Created an isolated Python environment inside `DAY-01/.venv` and installed the required `llm` and `llm-groq` packages:
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
pip install llm llm-groq requests
```

### 2. Groq API Exercises (`DAY-01/groq/`)
Configured the Groq API key (`llm keys set groq` and `export GROQ_API_KEY=...`) and ran the following scripts, saving each output with `tee`:
* **`1_groq_demo.py`** — Basic single-prompt API call using `llm`.
* **`2_groq_message_response.py`** — Stateless API calls using a `system` prompt (`tutor_rule`).
* **`3_groq_chat.py`** — Stateful multi-turn conversation using `model.conversation()`.
* **`request_api.py`** — Direct HTTP POST request to Groq's `/chat/completions` endpoint using `requests`.

### 3. Local Ollama Exercises (`DAY-01/ollama/`)
Installed Ollama on macOS, started the local server (`ollama serve`), and tested the `llama3.2` model locally:
* Verified installation and server status (`ollama --version`, `curl http://localhost:11434`).
* Ran interactive chat (`ollama run llama3.2`) and single-prompt CLI commands.
* Tested programmatic local inference via `curl` against `http://localhost:11434/api/chat`.

---

## DAY-02: Support-Ticket Classifier Assignment

All four parts of the assignment are stored inside `DAY-02/` and executed using the active `.venv` from `DAY-01/`:

1. **Test Dataset (`tickets.json`):** Created 5 fictional support tickets pre-labeled across `Billing`, `Technical`, and `Account`.
2. **Zero-Shot vs. Few-Shot (`compare.py` → `compare_output.txt`):** Evaluated both prompting strategies on the same 5 tickets with `temperature=0` fixed for a fair comparison.
3. **JSON Template Test (`json_test.py` → `jsonTest_output.txt`):** Enforced a strict `{"category": "<label>"}` JSON output format and counted valid `json.loads()` responses.
4. **Final Submission (`submission.txt`):** Compiled both prompts, both routing scores (`X/5`), the valid JSON score (`X/5`), and one key limitation.

---

## DAY-03: Retrieval-Augmented Generation (RAG) Assignment

Stored inside `DAY-03/RAG.ipynb`, using `Qwen/Qwen2.5-3B-Instruct` (or `Qwen/Qwen2.5-1.5B-Instruct` on CPU) with greedy decoding and `sentence-transformers/all-MiniLM-L6-v2` over AcmeCloud policy documents (`POL-01` to `POL-05`) and sample customer support tickets:

1. **No-RAG Baseline:** Ran a customer support baseline without policy retrieval to observe assumptions and missing policy details.
2. **Chunking Comparison:** Compared naive 180-character chunking against section-aware policy chunks (`POL-01`–`POL-05`) to keep policy rules and conditions intact.
3. **Retrieval Comparison:** Compared exact keyword overlap retrieval against dense vector retrieval (`all-MiniLM-L6-v2` cosine similarity) across sample tickets.
4. **Grounded vs. Unretrieved Context:** Kept the question, system prompt, and generation settings fixed while varying retrieved policy excerpts with policy ID citations.
5. **Top-K Lab & Context Experiment:** Evaluated retrieval coverage and grounded answers across `TOP_K` settings and compared full/multi-policy context against targeted policy excerpts.[cite: 2]

---

## DAY-04: Tool Calling & Model Context Protocol (MCP) Assignment

Stored inside `DAY-04/mcp.ipynb`, building an AcmeCloud customer-support assistant using `Qwen/Qwen2.5-3B-Instruct` (or `Qwen/Qwen2.5-1.5B-Instruct` on CPU) with greedy decoding and the `mcp` Python SDK over `stdio` transport:

1. **No-Tool Baseline:** Tested the assistant without external tools on live refund status queries (`R101`) to verify it avoids fabricating customer records.
2. **Direct Function Calling:** Defined JSON tool schemas (`mcp.types.Tool`), parsed Qwen `<tool_call>` markers, validated arguments via `jsonschema`, and executed local Python functions (`acme_data.py`) in a single round trip.
3. **MCP Server & Direct Client Invocation:** Implemented an `MCPServer` (`acme_server.py`) exposing tools, URI resources (`acme://support/contact`), and reusable prompts (`support_reply`), and invoked tools directly via `ClientSession` (`tools/list`, `tools/call`) without an LLM.
4. **LLM + MCP & Host Authorization:** Connected the assistant to dynamically discovered MCP tools while enforcing a host-level `READ_ONLY` allowlist that permits `get_refund_status` and `get_account_status` but denies state-changing actions like `unlock_account`.
5. **Student Lab Extension:** Dynamically registered `get_account_status` on the MCP server and verified end-to-end discovery, schema validation, and execution (`C102`) without modifying host orchestration or dispatch code[cite: 1].