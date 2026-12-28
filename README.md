# BugScope – Visual Python Debugging Detective

**BugScope** is a beginner-friendly Python debugging tool designed to help new programmers understand common coding mistakes through static analysis, visual investigation, and AI-assisted explanations.

Instead of simply displaying an error message, BugScope investigates the submitted code, identifies supported issues, highlights problematic lines, and helps beginners understand what went wrong.

## Features

### 1. Static Code Analysis
- Analyzes Python source code using Python's Abstract Syntax Tree (AST).
- Detects syntax errors.
- Identifies certain out-of-range list indexing issues.
- Displays the error location, severity, and supporting code evidence.

### 2. Visual Code Investigation
- Identifies simple list declarations.
- Displays list elements with their corresponding indices.
- Shows the list length and valid indices.
- Helps beginners understand how Python list indexing works.

### 3. Problematic Line Detection
- Highlights detected problematic lines.
- Displays the relevant error message alongside the highlighted code.
- Makes it easier to locate potential mistakes.

### 4. AI Detective Report
- Uses the Qwen2.5-Coder model through Ollama.
- Provides beginner-friendly explanations of detected issues.
- Suggests possible corrections.
- Provides additional debugging guidance.

## Technologies Used

- **Python** – Main programming language
- **Streamlit** – Web application interface
- **Python AST** – Static code analysis
- **Ollama** – Local AI model integration
- **Qwen2.5-Coder 1.5B Instruct** – AI-assisted code explanation

## Open-Source AI Model

**Model:** Qwen2.5-Coder-1.5B-Instruct

**Hugging Face:** https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

**Ollama model:** `qwen2.5-coder:1.5b-instruct`

The model runs locally through Ollama.

## Project Structure

```text
sosc-challenge-2/
│
├── app.py
├── analyzer.py
├── visualizer.py
├── ast_demo.py
├── test_visualizer.py
├── requirements.txt
├── README.md
├── AI-LOG.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python installed
- Ollama installed
- Git (for cloning the repository)

### Step 1: Clone the repository

```bash
git clone https://github.com/meghanapatgar30/sosc-challenge-2.git
cd sosc-challenge-2
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the AI model

Make sure Ollama is installed and running, then execute:

```bash
ollama pull qwen2.5-coder:1.5b-instruct
```

### Step 5: Run BugScope

```bash
streamlit run app.py
```

The application will open in your browser.

## How to Use

1. Open BugScope.
2. Paste Python code into the code editor or upload a `.py` file.
3. Click **Investigate Code**.
4. Review the static analysis findings.
5. Explore the visual representation of lists and their indices.
6. Check the highlighted problematic lines.
7. Read the AI Detective Report for additional explanations and suggestions.

## Testing

The project includes basic tests for the static analyzer and visualizer.

Run the analyzer tests:

```bash
python analyzer.py
```

Run the visualizer tests:

```bash
python test_visualizer.py
```

## Current Scope and Limitations

BugScope is a beginner-focused prototype, not a complete Python debugging environment.

- Static analysis currently supports selected syntax errors and simple list-indexing cases.
- List visualization supports simple top-level literal list assignments.
- It does not execute submitted user code.
- It does not detect every possible Python bug.
- AI-generated explanations may occasionally be inaccurate and should be verified.

## Purpose

BugScope aims to make debugging less confusing for beginners by combining code analysis, visual explanations, and AI-assisted guidance in one simple interface.

**Built for the SOSC Recruitment Round 2 Technical Challenge – Challenge 2: Build with Open Source AI.**
