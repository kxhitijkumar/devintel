import ast
import os
from typing import List, Dict

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self, source_code, file_path):
        self.source_code = source_code
        self.file_path = file_path
        self.symbols = []
        self.lines = source_code.splitlines()

    def visit_FunctionDef(self, node):
        calls = [n.func.id for n in ast.walk(node) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
        
        symbol = {
            "file": self.file_path,
            "type": "function",
            "name": node.name,
            "code": ast.get_source_segment(self.source_code, node),
            "docstring": ast.get_docstring(node) or "",
            "calls": list(set(calls)),
            "start_line": node.lineno,
            "end_line": node.end_lineno
        }
        self.symbols.append(symbol)
        self.generic_visit(node)

def ingest_repository(repo_path: str) -> List[Dict]:
    all_symbols = []
    for root, _, files in os.walk(repo_path):
        if any(d in root for d in [".git", "__pycache__", "venv", "data"]): continue
        for file in files:
            if file.endswith(".py"):
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, repo_path)
                with open(full_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    try:
                        tree = ast.parse(content)
                        analyzer = CodeAnalyzer(content, rel_path)
                        analyzer.visit(tree)
                        all_symbols.extend(analyzer.symbols)
                    except SyntaxError:
                        continue
    return all_symbols