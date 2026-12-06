# Groq AI Integration with Python

A beginner-friendly project demonstrating how to connect Python
applications to Large Language Models (LLMs) using the Groq API.

This guide explains how to set up and run all four Python programs in
**Visual Studio Code (VS Code) on Windows**. It is written for beginners
and keeps the original Python files and their code unchanged.

------------------------------------------------------------------------

## Table of Contents

1.  [Project Overview](#1-project-overview)
2.  [Project Structure](#2-project-structure)
3.  [Technologies Used](#3-technologies-used)
4.  [Prerequisites](#4-prerequisites)
5.  [Install Python](#5-install-python)
6.  [Install Visual Studio Code](#6-install-visual-studio-code)
7.  [Prepare the Project Folder](#7-prepare-the-project-folder)
8.  [Open the Project in VS Code](#8-open-the-project-in-vs-code)
9.  [Create a Virtual Environment](#9-create-a-virtual-environment)
10. [Install Required Packages](#10-install-required-packages)
11. [Get and Configure Your Groq API
    Key](#11-get-and-configure-your-groq-api-key)
12. [Configure the LLM Groq Plugin](#12-configure-the-llm-groq-plugin)
13. [Select the Python Interpreter](#13-select-the-python-interpreter)
14. [Run Each Python Program](#14-run-each-python-program)
15. [Understand the Four Programs](#15-understand-the-four-programs)
16. [Troubleshooting](#16-troubleshooting)
17. [Security Best Practices](#17-security-best-practices)
18. [Daily Workflow](#18-daily-workflow)
19. [Deactivate the Virtual
    Environment](#19-deactivate-the-virtual-environment)
20. [Useful Resources](#20-useful-resources)

------------------------------------------------------------------------

## 1. Project Overview

This project contains four Python programs that demonstrate different
ways to work with AI models through Groq:

-   Send a basic prompt to an AI model.
-   Use system instructions to guide AI responses.
-   Maintain context across multiple turns in a conversation.
-   Send a direct HTTP request to the Groq API and read its JSON
    response.

**How the project works:** Your Python programs run on your computer.
They send requests over the internet to Groq's cloud service, which runs
the AI model and returns a response. You do not need to download the
large AI models onto your laptop.

## 2. Project Structure

Name your project folder exactly:

``` text
Day 1/
```

Place the five supplied files inside it:

``` text
Day 1/
│
├── 1_groq_demo.py
├── 2_groq_message_response.py
├── 3_groq_chat.py
├── request_api.py
├── venv_setup.txt
└── .venv/                 # Created during setup
```

### File descriptions

  -----------------------------------------------------------------------
  File                                Purpose
  ----------------------------------- -----------------------------------
  `1_groq_demo.py`                    Sends a basic prompt to a Groq
                                      model and prints the response.

  `2_groq_message_response.py`        Demonstrates system instructions
                                      and two independent prompt calls.

  `3_groq_chat.py`                    Demonstrates a multi-turn
                                      conversation that retains earlier
                                      turns.

  `request_api.py`                    Calls the Groq Chat Completions API
                                      directly using `requests`.

  `venv_setup.txt`                    Contains the original
                                      virtual-environment setup commands.

  `.venv/`                            Isolated Python environment created
                                      on your computer.
  -----------------------------------------------------------------------

Keep the supplied Python filenames and source code unchanged.

## 3. Technologies Used

-   Python 3
-   Visual Studio Code
-   Groq API
-   `llm` Python package
-   `llm-groq` plugin
-   `requests` Python package
-   HTTP and JSON

## 4. Prerequisites

Before starting, you need:

1.  A Windows laptop or desktop.
2.  An internet connection.
3.  Permission to install applications on the computer.
4.  A Groq account and API key.
5.  The five project files supplied with this project.

The commands in this README use **Windows PowerShell**. Commands for
macOS or Linux are different.

## 5. Install Python

1.  Visit https://www.python.org/downloads/
2.  Download a suitable Python 3 version for Windows.
3.  Run the installer.
4.  On the first installer screen, select **Add Python to PATH**.
5.  Select **Install Now** and finish the installation.

Open PowerShell and check the installation:

``` powershell
python --version
```

You should see a Python 3 version.

Check pip:

``` powershell
python -m pip --version
```

If Windows cannot find `python`, reopen the terminal. If it is still not
found, check the Python installation and PATH setting.

## 6. Install Visual Studio Code

1.  Visit https://code.visualstudio.com/download
2.  Download and install Visual Studio Code for Windows.
3.  Open VS Code.
4.  Select the **Extensions** icon on the left, or press
    `Ctrl + Shift + X`.
5.  Search for **Python**.
6.  Install the Python extension published by Microsoft.

VS Code Python guide:
https://code.visualstudio.com/docs/python/python-tutorial

## 7. Prepare the Project Folder

1.  Create a folder on your computer named `Day 1`.
2.  Copy these five files into that folder:
    -   `1_groq_demo.py`
    -   `2_groq_message_response.py`
    -   `3_groq_chat.py`
    -   `request_api.py`
    -   `venv_setup.txt`
3.  Do not rename or edit the supplied Python files.

Your folder path may look like:

``` text
C:\Users\YourUserName\Documents\Day 1
```

The actual path depends on where you create the folder.

## 8. Open the Project in VS Code

1.  Start VS Code.
2.  Select **File → Open Folder**.
3.  Find and select the `Day 1` folder.
4.  Select **Open**.
5.  If VS Code asks whether you trust the folder, confirm only if it is
    your own project and you trust its contents.

Open the integrated terminal using **Terminal → New Terminal**, or
press:

``` text
Ctrl + `
```

Choose PowerShell as the terminal profile if necessary.

Check the current folder:

``` powershell
Get-Location
```

The path shown should end in `Day 1`.

## 9. Create a Virtual Environment

A virtual environment keeps this project's Python packages separate from
packages used by other projects.

Run the following commands one at a time in the VS Code PowerShell
terminal.

### Step 1: Check Python

``` powershell
python --version
```

### Step 2: Create the environment

``` powershell
python -m venv .venv
```

This creates a `.venv` folder inside `Day 1`.

### Step 3: Allow activation scripts for this PowerShell session

``` powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

This setting applies to the current PowerShell process only.

### Step 4: Activate the environment

``` powershell
.\.venv\Scripts\Activate.ps1
```

After activation, the terminal prompt should begin with `(.venv)`, for
example:

``` text
(.venv) PS C:\Users\YourUserName\Documents\Day 1>
```

If you see `(.venv)`, activation succeeded.

## 10. Install Required Packages

Keep the virtual environment activated.

### Step 1: Upgrade pip

``` powershell
python -m pip install --upgrade pip
```

### Step 2: Install the LLM package

``` powershell
python -m pip install llm
```

### Step 3: Install the Groq plugin

``` powershell
python -m pip install llm-groq
```

### Step 4: Install Requests

``` powershell
python -m pip install requests
```

`requests` is required by `request_api.py`.

### Step 5: Check installed packages

``` powershell
python -m pip list
```

Confirm that `llm`, `llm-groq`, and `requests` appear in the package
list.

## 11. Get and Configure Your Groq API Key

The programs send requests to Groq, so you need an API key.

### Step 1: Create or sign in to your Groq account

Visit:

https://console.groq.com/

### Step 2: Create an API key

1.  Open the API Keys section in the Groq Console.
2.  Create a new key.
3.  Copy the key.
4.  Keep it private. Do not share it or commit it to GitHub.

The Groq Console interface may change over time.

### Step 3: Set the environment variable

In the VS Code PowerShell terminal, run:

``` powershell
$env:GROQ_API_KEY="YOUR_ACTUAL_GROQ_API_KEY"
```

Replace the placeholder with the key you created. Do not type the
placeholder literally.

### Step 4: Verify that the variable is set

``` powershell
python -c "import os; print('API key configured:', bool(os.getenv('GROQ_API_KEY')))"
```

Expected result:

``` text
API key configured: True
```

This only checks that a value exists; it does not verify that the key is
valid.

**Important:** This PowerShell environment variable lasts only for the
current terminal session. Set it again in a new terminal session before
running `request_api.py`.

## 12. Configure the LLM Groq Plugin

The first three programs use the `llm` package and the `llm-groq`
plugin. The plugin stores its key separately from the environment
variable used by `request_api.py`.

With `.venv` activated, run:

``` powershell
llm keys set groq
```

When prompted, paste your Groq API key and follow the instructions.

Then list the models known to the installed `llm` setup:

``` powershell
llm models
```

The first three supplied programs request this model:

``` text
groq/openai/gpt-oss-120b
```

The direct API program requests this model:

``` text
qwen/qwen3.8-27b
```

**Model compatibility check:** A model being available from Groq does
not automatically mean every version of the `llm-groq` plugin recognizes
the same model identifier. Confirm that the exact identifier used by the
original program is supported by your installed plugin and is currently
available to your Groq account. If it is not listed or is rejected,
consult the plugin and Groq model documentation. This README does not
change your original code or model names.

## 13. Select the Python Interpreter in VS Code

Make VS Code use the project's virtual environment:

1.  Press `Ctrl + Shift + P`.
2.  Search for `Python: Select Interpreter`.
3.  Select the interpreter inside the `Day 1` folder.
4.  Choose the path:

``` text
.venv\Scripts\python.exe
```

If it does not appear, choose **Enter interpreter path** and browse to
`.venv\Scripts\python.exe`.

## 14. Run Each Python Program

Before running a program, check that:

-   The terminal is open in the `Day 1` folder.
-   The virtual environment is activated.
-   The required packages are installed.
-   The Groq plugin key is configured for the first three programs.
-   `GROQ_API_KEY` is set in the current terminal for `request_api.py`.
-   The requested model is available and supported.

Run each file separately.

### Program 1: Basic Groq AI Demo

File:

``` text
1_groq_demo.py
```

Command:

``` powershell
python 1_groq_demo.py
```

The program imports `llm`, selects `groq/openai/gpt-oss-120b`, asks the
model to explain artificial intelligence in simple words, and prints the
returned text.

### Program 2: System Instructions and Independent Responses

File:

``` text
2_groq_message_response.py
```

Command:

``` powershell
python 2_groq_message_response.py
```

The program defines a Python tutor instruction. It makes one prompt call
about Python lists and a separate prompt call about Python dictionaries.
It passes the system instruction to each call.

These are independent calls; the second call does not automatically
receive the first call's conversation history.

### Program 3: Multi-Turn Conversation

File:

``` text
3_groq_chat.py
```

Command:

``` powershell
python 3_groq_chat.py
```

The program creates a conversation object, asks how to loop through a
list, and then asks a follow-up question in the same conversation. The
conversation object retains the earlier turns as context for the
follow-up.

### Program 4: Direct Groq API Request

File:

``` text
request_api.py
```

First set the API key in the current PowerShell terminal if you have
opened a new one:

``` powershell
$env:GROQ_API_KEY="YOUR_ACTUAL_GROQ_API_KEY"
```

Then run:

``` powershell
python request_api.py
```

The program uses `requests.post()` to send a JSON payload to the Groq
Chat Completions endpoint. It prints the HTTP status code and formatted
JSON response, then checks the HTTP response for an error.

A successful request commonly returns HTTP status `200`. The generated
response text can vary.

## 15. Understand the Four Programs

  ------------------------------------------------------------------------------
  Program                        Main concept            What you learn
  ------------------------------ ----------------------- -----------------------
  `1_groq_demo.py`               Basic prompting         Send a prompt and
                                                         receive an AI response.

  `2_groq_message_response.py`   System instructions     Guide responses and
                                                         make independent calls.

  `3_groq_chat.py`               Conversation object     Keep previous turns as
                                                         context.

  `request_api.py`               Direct REST API         Send HTTP requests and
                                                         read JSON responses.
  ------------------------------------------------------------------------------

### Key terms

-   **Prompt:** A question or instruction sent to an AI model.
-   **System instruction:** Guidance that defines the model's role or
    response behaviour.
-   **Independent call:** A separate request that does not automatically
    share earlier conversation history.
-   **Multi-turn conversation:** A sequence of messages where earlier
    turns can be included as context.
-   **REST API:** A way for software applications to communicate using
    HTTP.
-   **JSON:** A structured data format used in API requests and
    responses.

## 16. Troubleshooting

### `python` is not recognized

**Possible cause:** Python is not installed correctly or is not on PATH.

**Try:** 1. Install Python from https://www.python.org/downloads/ 2.
Select **Add Python to PATH** during installation. 3. Restart VS Code.
4. Run `python --version` again.

### `ModuleNotFoundError: No module named 'llm'`

Install the package in the active environment:

``` powershell
python -m pip install llm
```

### `ModuleNotFoundError: No module named 'requests'`

Install Requests:

``` powershell
python -m pip install requests
```

### `KeyError: 'GROQ_API_KEY'`

The environment variable is missing from the current terminal. Set it
again:

``` powershell
$env:GROQ_API_KEY="YOUR_ACTUAL_GROQ_API_KEY"
```

### HTTP 401 Unauthorized

Check that the API key is correct, active, and belongs to the intended
Groq account. Do not publish the key when asking for help.

### HTTP 429 Too Many Requests

The request may have reached an account or model rate limit. Check your
Groq Console usage and rate-limit information, then retry when
permitted.

### Model not found or unsupported model

Check the exact model identifier, current Groq model availability,
account access, and installed plugin compatibility. Do not assume that
an API model identifier is automatically supported by the `llm-groq`
plugin.

### PowerShell says scripts are disabled

Run this in the current PowerShell session:

``` powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Then activate:

``` powershell
.\.venv\Scripts\Activate.ps1
```

### VS Code is using the wrong Python

Press `Ctrl + Shift + P`, select **Python: Select Interpreter**, and
choose:

``` text
.venv\Scripts\python.exe
```

## 17. Security Best Practices

-   Never publish your Groq API key on GitHub.
-   Never share your API key in screenshots, messages, or public
    repositories.
-   Do not hardcode private API keys into Python source files.
-   If a key is exposed, revoke it in the Groq Console and create a
    replacement.
-   Do not upload your `.venv` directory to GitHub.

For a Git repository, create a `.gitignore` file in the project root
containing:

``` gitignore
.venv/
__pycache__/
*.pyc
.env
```

The `.gitignore` file is optional for running the programs, but
recommended if you publish the project.

## 18. Daily Workflow

Whenever you reopen the project in VS Code:

### Step 1: Open the folder

Open the `Day 1` folder in VS Code.

### Step 2: Open a new terminal

Select **Terminal → New Terminal**.

### Step 3: Activate the virtual environment

``` powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Set the API key for the direct API program

``` powershell
$env:GROQ_API_KEY="YOUR_ACTUAL_GROQ_API_KEY"
```

You generally do not need to configure the `llm` plugin key again after
it has been saved successfully.

### Step 5: Run a program

For example:

``` powershell
python 1_groq_demo.py
```

Use the corresponding filename to run another program.

## 19. Deactivate the Virtual Environment

When you finish working, run:

``` powershell
deactivate
```

The `(.venv)` prefix will disappear from the terminal prompt.

To work on the project again, activate the environment using the command
in Section 18.

## 20. Useful Resources

  -----------------------------------------------------------------------------------------------
  Resource                            Official link
  ----------------------------------- -----------------------------------------------------------
  Python downloads                    https://www.python.org/downloads/

  Visual Studio Code                  https://code.visualstudio.com/

  VS Code Python guide                https://code.visualstudio.com/docs/python/python-tutorial

  Groq Console                        https://console.groq.com/

  Groq API Quickstart                 https://console.groq.com/docs/quickstart

  Groq model documentation            https://console.groq.com/docs/models

  LLM Python package                  https://pypi.org/project/llm/

  LLM Groq plugin                     https://pypi.org/project/llm-groq/

  Requests documentation              https://requests.readthedocs.io/
  -----------------------------------------------------------------------------------------------

------------------------------------------------------------------------

## Final Setup Checklist

Use this checklist to confirm that the setup is complete:

-   [ ] Python is installed and works in PowerShell.
-   [ ] VS Code is installed.
-   [ ] Microsoft Python extension is installed.
-   [ ] The project folder is named `Day 1`.
-   [ ] All five supplied files are in the project folder.
-   [ ] The `.venv` virtual environment is created.
-   [ ] The virtual environment is activated.
-   [ ] pip is upgraded.
-   [ ] `llm` is installed.
-   [ ] `llm-groq` is installed.
-   [ ] `requests` is installed.
-   [ ] The Groq API key is configured for the current terminal.
-   [ ] The LLM Groq plugin key is configured.
-   [ ] The correct VS Code Python interpreter is selected.
-   [ ] The required model identifiers are supported and available.
-   [ ] Each Python program has been tested.

## Conclusion

This project provides a practical introduction to connecting Python
applications with Large Language Models through Groq.

By running all four programs, you can practise basic AI prompting,
system instructions, independent API calls, multi-turn conversations,
and direct REST API integration.

**Happy Learning and Happy Coding!** 🚀
