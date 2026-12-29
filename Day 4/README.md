# Tool Calling & Model Context Protocol (MCP)

A hands-on Jupyter Notebook demonstrating how a Large Language Model (LLM) can request external operations through tool calling and how the Model Context Protocol (MCP) standardizes tool discovery and invocation.

## Overview

This project builds a fictional **AcmeCloud customer-support assistant** and explores three approaches:

1. **Direct function calling** – the host application defines tool schemas, receives a tool request from the LLM, validates it, and executes a local Python function.
2. **MCP without an LLM** – an MCP client connects to a server, discovers available capabilities, and calls a tool directly.
3. **LLM + MCP** – the host dynamically discovers MCP tools and makes them available to the LLM without writing a separate dispatch function for each tool.

The notebook also demonstrates MCP resources and prompts, plus the difference between validating a tool request and authorizing its execution.

## Learning Objectives

- Understand the boundary between an LLM and the host application.
- Learn how function/tool calling works.
- Parse and validate model-generated tool requests.
- Understand MCP client-server communication.
- Discover tools using `tools/list` and invoke them using `tools/call`.
- Work with MCP tools, resources, and prompts.
- Apply a host-side permission allowlist.
- Understand why discovering a tool does **not** automatically grant permission to execute it.

## Project Structure

The notebook creates two Python files while it runs:

```text
.
├── session-4-tool-calling-model-context-protocol.ipynb
├── acme_data.py       # Shared fictional customer/refund business logic
├── acme_server.py     # MCP server exposing tools, a resource, and a prompt
└── README.md
```

`acme_data.py` and `acme_server.py` are written by notebook cells using Jupyter's `%%writefile` magic. They may not exist until those cells have been executed.

## Technologies Used

- Python
- Jupyter Notebook / Kaggle Notebook
- Hugging Face Transformers
- Qwen 2.5 Instruct
- PyTorch
- Model Context Protocol (MCP) Python SDK
- JSON Schema validation (`jsonschema`)
- Standard Python modules: `json`, `re`, `sys`, `pathlib`, `asyncio`-compatible context management, and logging

## Model

The notebook selects a model based on whether a CUDA GPU is available:

- GPU available: `Qwen/Qwen2.5-3B-Instruct`
- CPU mode: `Qwen/Qwen2.5-1.5B-Instruct`

The model and tokenizer are downloaded from Hugging Face when the notebook first loads them. A GPU is recommended for a smoother experience; CPU execution may be slower.

## Setup and Run

### Option 1: Run in Kaggle

1. Upload the notebook to Kaggle, or open it in a Kaggle Notebook environment.
2. Select a GPU accelerator if one is available (recommended).
3. Enable Internet access if your Kaggle environment requires it to download the Python packages and Hugging Face model.
4. Run the notebook cells from top to bottom.
5. Review the printed model output, parsed tool request, tool result, MCP-discovered capabilities, and final assistant response.

### Option 2: Run in Jupyter

Use a Python environment compatible with the installed versions of PyTorch, Transformers, and the MCP SDK.

Install the packages:

```bash
pip install --upgrade "mcp[cli]" transformers torch jsonschema
```

Then launch Jupyter:

```bash
pip install notebook
jupyter notebook
```

Open the notebook and execute the cells in order. The notebook uses Jupyter-specific features such as `%%writefile` and top-level `await`, so run it in a compatible notebook environment rather than as a regular `.py` script.

> **Note:** PyTorch installation can vary by operating system and CUDA version. If needed, install the appropriate PyTorch build for your system using the official PyTorch installation instructions.

## How It Works

### 1. LLM without tools

The notebook first asks the model about refund `R101` without giving it customer records or tools. This illustrates that a model cannot verify private application data merely by generating a plausible response.

### 2. Direct function calling

The notebook defines shared business functions and tool schemas. The model generates a tool request; the host then:

1. Parses the generated tool-call content.
2. Checks the request structure.
3. Validates the arguments against the JSON schema.
4. Executes the registered Python function.
5. Adds the tool result to the conversation.
6. Requests a final natural-language response from the model.

The model requests the operation; the host executes it.

### 3. MCP server and client

The notebook creates an MCP server named `AcmeCloud`. It exposes:

- **Tools:** refund-status lookup and account unlocking.
- **Resource:** `acme://support/contact`.
- **Prompt:** `support_reply`.

The client starts the server as a separate local process using the **stdio transport**, initializes an MCP session, discovers capabilities, and invokes them. No public server endpoint is required for this local demonstration.

### 4. LLM connected to MCP

The host discovers tool definitions from the MCP server and passes the schemas to the Qwen model. When the model requests a tool, the host uses an MCP client adapter to invoke it.

The LLM does not connect to the MCP server directly. The host application coordinates the model, permissions, and MCP client.

### 5. Authorization

The host uses a read-only allowlist:

- `get_refund_status`
- `get_account_status`

The `unlock_account` tool is discoverable but is not authorized by this policy. The host denies it before sending the request to the MCP server.

This demonstrates an important distinction:

- **Validation:** Is the request well-formed and are its arguments valid?
- **Authorization:** Is this operation permitted?

A valid request can still be denied.

## Demo Data

The notebook uses fictional, in-memory data:

| ID | Example data |
|---|---|
| Refund `R101` | Approved, ₹1,200 |
| Refund `R102` | Pending, ₹450 |
| Customer `C101` | Active |
| Customer `C102` | Locked |

These records are for learning and testing only. They are not connected to a real customer-support system or payment service.

## Student Lab

The notebook includes an extension exercise:

1. Ask for the account status of customer `C102` before the account-status tool is registered.
2. Uncomment the `get_account_status` registration in `acme_server.py` (in the notebook cell that writes the server file).
3. Rerun that cell and ask the question again.
4. Try another customer ID and an unknown ID.
5. Compare a successful tool call with a denied `unlock_account` request.
6. Explain why tool discovery does not imply authorization.

The existing host allowlist already includes `get_account_status`. The notebook intentionally leaves its server registration commented out at first.

## Important Limitations

- This is an educational local demo, not a production customer-support application.
- The customer and refund data are hard-coded and stored in memory; changes do not persist after the Python process restarts.
- The notebook demonstrates one tool-call round trip per assistant turn, not an unrestricted multi-step agent loop.
- The example host-side allowlist is not a complete production security boundary. Real systems also need server-side identity checks, authorization, least-privilege access, approval for sensitive operations, and audit logging.
- Model tool selection can be incorrect. A failure to request the intended tool is different from an MCP transport or server failure.
- The selected Hugging Face model requires a model download and sufficient memory.

## Key Takeaways

- Function calling lets an LLM request an operation; it does not execute the Python function itself.
- MCP standardizes how compatible clients discover and invoke server capabilities.
- An MCP client can call tools without using an LLM.
- MCP tools, resources, and prompts are distinct capabilities.
- The host remains responsible for deciding which tool requests are allowed.
- Adding a discoverable server capability does not require model retraining, but the host must still enforce appropriate permissions.

## Author

Add your name and relevant course / institution details here.

## License

No license is specified in the source notebook. Add a license (for example, MIT) only if you have the rights and intend to make the project available under those terms.
