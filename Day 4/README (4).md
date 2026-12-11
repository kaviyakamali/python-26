# Tool Calling & Model Context Protocol (MCP)

## Overview

This notebook demonstrates how a Large Language Model (LLM) can access
external information and capabilities without being retrained. It builds
a fictional **AcmeCloud customer-support assistant** and compares three
approaches:

1.  **Direct function calling** --- the host defines tool schemas and
    executes registered Python functions.
2.  **MCP without an LLM** --- an MCP client discovers and invokes
    server capabilities directly.
3.  **LLM + MCP** --- the host supplies dynamically discovered MCP tools
    to the LLM and routes approved requests through the MCP client.

The notebook uses a local MCP server over **stdio** transport.

## Learning outcomes

After completing the notebook, you should be able to:

-   Explain the boundary between the LLM and the host application.
-   Understand that a model generates a tool request; it does not
    execute Python itself.
-   Parse and validate a model-generated tool call.
-   Discover tools and their input schemas through MCP.
-   Invoke MCP tools without using an LLM.
-   Distinguish schema validation from authorization.
-   Identify MCP resources, prompts, and tools.

## Project structure

The notebook writes two Python modules:

  -----------------------------------------------------------------------
  File                                Purpose
  ----------------------------------- -----------------------------------
  `acme_data.py`                      Shared fictional business logic
                                      used by both direct calls and the
                                      MCP server.

  `acme_server.py`                    MCP server that exposes tools, a
                                      resource, and a reusable prompt.
  -----------------------------------------------------------------------

The notebook itself loads the language model, runs the host
orchestration, connects to the MCP server, and demonstrates the
workflows.

## Technologies and libraries

-   Python
-   PyTorch
-   Hugging Face Transformers
-   Qwen 2.5 Instruct
-   MCP Python SDK (`mcp[cli]`)
-   JSON Schema validation (`jsonschema`)
-   Python asynchronous programming (`asyncio` / `asynccontextmanager`)

## Model selection

The notebook selects the model based on hardware availability:

-   GPU available: `Qwen/Qwen2.5-3B-Instruct`
-   Otherwise: `Qwen/Qwen2.5-1.5B-Instruct`

The model is loaded with the matching tokenizer. Greedy decoding
(`do_sample=False`) is used for reproducible demonstrations.

## Setup

Run the notebook in an environment that supports Python and can download
the required model and packages.

Install the MCP SDK:

``` bash
pip install --upgrade "mcp[cli]"
```

The notebook also imports PyTorch, Transformers, and `jsonschema`.
Install them if they are not already available:

``` bash
pip install torch transformers jsonschema
```

Then open and run `Tool Calling & MCP.ipynb` from top to bottom. Model
download and initialization may take time and require sufficient memory.

## Fictional support data

The shared business-logic module contains sample records:

  Record            Sample value
  ----------------- ---------------------
  Refund `R101`     Approved; INR 1,200
  Refund `R102`     Pending; INR 450
  Customer `C101`   Active
  Customer `C102`   Locked

These are demonstration records only. They are not connected to a real
customer or payment system.

The module provides three functions:

-   `get_refund_status(refund_id)` --- returns a refund record or a
    not-found error.
-   `get_account_status(customer_id)` --- returns an account status or a
    not-found error.
-   `unlock_account(customer_id)` --- changes a fictional account to
    active, or returns a not-found error.

## Workflow 1: Direct function calling

The host defines a tool schema and maps the tool name to a local Python
function.

The round trip is:

1.  The host sends the user question and available tool definitions to
    the model.
2.  The model generates a tool request or ordinary text.
3.  The host parses the Qwen `<tool_call>` marker and JSON arguments.
4.  The host validates the tool name and arguments against the schema.
5.  The host executes the registered Python function.
6.  The host appends the assistant's tool request and the tool result to
    the conversation.
7.  The model generates a final answer using the returned result.

The parser in this notebook supports **one tool call per round trip**.
It rejects malformed or multiple tool calls.

Important: the model requests an operation; the host is responsible for
validating and executing it.

## Workflow 2: MCP without an LLM

MCP standardizes how compatible clients and servers discover and invoke
capabilities.

The notebook starts the MCP server as a separate process and connects to
it using stdio. During initialization, the client and server negotiate
protocol information and capabilities.

The client then:

-   Calls `tools/list` to discover available tools and their schemas.
-   Calls `tools/call` to invoke a selected tool.
-   Calls `resources/list` and `resources/read` to discover and read a
    resource.
-   Calls `prompts/list` and `prompts/get` to discover and retrieve a
    reusable prompt.

An LLM is **not required** for MCP discovery or invocation. A client can
call a tool directly when it knows which tool and arguments to use.

## Workflow 3: LLM + dynamically discovered MCP tools

The host discovers tool definitions from the MCP server and supplies
those schemas to the LLM in the model's expected tool format.

When the model requests a tool:

1.  The host parses and validates the request.
2.  The host checks its authorization policy.
3.  If allowed, the host calls the MCP server through the client
    session.
4.  The host returns the tool result to the model.
5.  The model produces the final response.

The model does not connect to the MCP server directly. The host manages
the model, client connection, validation, authorization, and tool-result
handoff.

## MCP capabilities in this notebook

  --------------------------------------------------------------------------
  Capability              Purpose                 Notebook example
  ----------------------- ----------------------- --------------------------
  Tools                   Callable operations     Refund-status lookup and
                                                  account unlock

  Resources               Data identified by a    `acme://support/contact`
                          URI                     

  Prompts                 Reusable prompt         `support_reply`
                          templates               
  --------------------------------------------------------------------------

The support-contact resource returns a fictional support directory
entry. The `support_reply` prompt provides a template for drafting a
concise support response.

Resources and prompts are retrieved by the host when needed; they are
not automatically inserted into the model's context.

## Validation and authorization

These are different checks:

-   **Validation** checks whether the requested tool exists and whether
    its arguments match the declared schema.
-   **Authorization** checks whether the host permits that operation to
    run.

A valid request can still be denied.

The notebook's host policy allows only these read-only tools:

``` python
READ_ONLY = {
    "get_refund_status",
    "get_account_status"
}
```

The `unlock_account` tool is registered on the server but is not in the
allowlist. The host therefore denies it before sending the call to the
server.

Tool discovery does not grant permission to execute a tool. Tool
descriptions and tool results must also be treated as untrusted data.

## Student lab

The notebook includes a 30-minute exercise to extend the assistant
without changing its orchestration or execution adapter.

1.  Ask for customer `C102`'s account status before the tool is
    registered. Record the discovered tools and model response.
2.  Uncomment the `get_account_status` registration in `acme_server.py`.
3.  Rerun the server-writing cell.
4.  Ask the account-status question again. A fresh server process is
    started for each connection, so discovery reflects the updated
    registration.
5.  Try another customer ID and an unknown ID.
6.  Test the unauthorized `unlock_account` request.
7.  Explain the difference between a model-selection failure, a tool
    error, and a host authorization denial.

Optional: add a new read-only capability, register it on the server, and
explicitly authorize it in the host policy. The goal is to observe that
dynamically discovered capabilities do not require tool-specific
dispatch code in the orchestration.

Restore the commented registration after the exercise.

## Key concepts

-   **Function calling** is the mechanism by which a model requests an
    operation.
-   **MCP** standardizes capability discovery and invocation between
    compatible clients and servers.
-   The **host** orchestrates the model and tool execution.
-   The **MCP client** manages the protocol connection.
-   The **MCP server** exposes tools, resources, and prompts.
-   **Schema validation** does not replace authorization.
-   MCP can be used without an LLM.
-   Adding a server tool does not require model retraining; the host can
    discover its schema dynamically.

## Limitations and security notes

-   This notebook demonstrates a single tool-call round trip, not a
    repeated agent loop.
-   The parser accepts one tool request per round trip.
-   The customer, refund, and support data are fictional.
-   The local demo is not a production security boundary.
-   Production systems should enforce identity and authorization on the
    server as well as in the host, apply least privilege, require
    approval for sensitive actions, and maintain audit logs.
-   Model output and tool-provided content should not be treated as
    trusted instructions.

## Expected understanding

By the end of the notebook, you should be able to answer:

1.  Does the model execute Python? **No.** It generates a request; the
    host executes the operation.
2.  Can MCP work without an LLM? **Yes.** An MCP client can discover and
    invoke tools directly.
3.  Does adding a server tool require model retraining? **No.** The host
    can discover the new schema and provide it to the model.
4.  Does discovering a tool authorize its execution? **No.**
    Authorization is a separate host/server responsibility.

## Next step

Extend the single-call demonstration into a controlled agent loop that
can perform multiple tool-call rounds, with explicit stopping
conditions, authorization checks, and execution limits.
