# DevIntel: Developer-Level Open-Source Code Intelligence Tool

DevIntel is a local, open-source, developer-focused code intelligence system designed to analyze entire repositories, understand structural relationships, and provide architectural insights. It serves as a lightweight, self-hosted alternative to AI code assistants like GitHub Copilot Chat or Cursor, but operates at a repository-wide scale and functions fully offline.

## 1. Overview

DevIntel utilizes Abstract Syntax Tree (AST) parsing, graph-based context expansion, and Retrieval-Augmented Generation (RAG) to provide deep insights into Python codebases. By running entirely on local hardware, it ensures that proprietary code never leaves the developer's machine.

## 2. Key Features

*   Full Repository Indexing: Parses and indexes every function, class, and method.
*   Structural Awareness: Uses AST parsing rather than naive text chunking to maintain code integrity.
*   Graph-Based Reasoning: Builds a call dependency graph to understand how different parts of the code interact.
*   Hybrid Retrieval: Combines semantic vector search with structural context expansion.
*   Local LLM Integration: Powered by Ollama for high-quality, offline reasoning.
*   Interactive CLI: A guided command-line interface for indexing, querying, and refactoring.

## 3. System Architecture

The system follows a structured pipeline:
1. Ingestion: The repository is traversed, and Python files are converted into structured symbols using AST.
2. Graph Construction: Call relationships are extracted to build a dependency graph.
3. Indexing: Code components are converted into vectors using the BAAI/bge-base-en-v1.5 model and stored in a FAISS index.
4. Retrieval: Relevant code is found via semantic search and expanded by traversing the call graph.
5. RAG Engine: A local LLM (e.g., Qwen2.5-Coder) processes the context to generate answers or optimizations.

## 4. Project Structure

```text
devintel/
├── app/
│   ├── config.py      # System configuration and paths
│   ├── graph.py       # Call graph construction logic
│   ├── index.py       # Vector database management
│   ├── ingest.py      # AST-based code parsing
│   ├── main.py        # Interactive CLI interface
│   ├── rag.py         # LLM prompt engineering
│   ├── retrieve.py    # Context retrieval and expansion
│   └── utils.py       # Helper functions
├── data/
│   ├── faiss.index    # Generated vector embeddings
│   └── metadata.json  # Structured symbol storage
├── requirements.txt   # Project dependencies
└── README.md          # Documentation
```

## 5. Prerequisites

*   Python 3.10 or higher
*   Ollama (installed and running)
*   At least 8GB of RAM (16GB recommended for LLM performance)

## 6. Installation

1. Install Ollama from the official website.
2. Pull the required model:
   ```bash
   ollama pull qwen2.5-coder:7b
   ```
3. Install the Python dependencies:
   ```bash
   pip install typer[all] sentence-transformers faiss-cpu networkx ollama rich questionary
   ```

## 7. Usage

Run the tool using the following command:
```bash
python -m app.main
```

The interactive menu provides three main options:

### Index a Repository
Scans a local directory, extracts all Python symbols, builds a call graph, and generates vector embeddings. This must be performed once per project or after significant code changes.

### Ask a Question (General Q&A)
Allows natural language questions about the codebase. Example: "How does the user authentication flow work?" or "Which modules depend on the database configuration?"

### Suggest Code Optimization (Refactor)
Analyzes specific functions or modules for performance bottlenecks, readability issues, and Pythonic best practices. It provides an analysis, refactored code, and a list of improvements.

## 8. Technical Specifications

*   Embedding Model: BAAI/bge-base-en-v1.5
*   Vector Store: FAISS (Facebook AI Similarity Search)
*   Graph Library: NetworkX
*   Parsing: Python standard library `ast`
*   LLM Backend: Ollama (Default: Qwen2.5-Coder)
*   CLI Framework: Typer and Questionary

## 9. Security and Privacy

DevIntel is built on a "local-first" philosophy:
*   No Cloud Calls: All processing happens on your CPU/GPU.
*   No Telemetry: No data regarding your queries or codebase is collected.
*   No External APIs: No reliance on OpenAI, Anthropic, or other third-party services.
*   Safe for Proprietary Code: Ideal for companies with strict data privacy requirements.

## 10. Limitations

*   The current MVP supports Python parsing only.
*   Indexing is not yet incremental (requires full re-indexing for changes).
*   Performance depends on local hardware capabilities.

## 11. Future Enhancements

*   Multi-language support using Tree-sitter.
*   Incremental indexing and Git-diff analysis.
*   VS Code and IDE integration.
*   Automated architecture diagram generation.
*   Security vulnerability heuristics.