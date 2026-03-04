import ast
from pathlib import Path
from typing import Dict, Any, List

from .base_parser import BaseParser
from ..utils.logger import get_logger

logger = get_logger(__name__)

class PythonParser(BaseParser):
    def parse(self, file_path: Path) -> Dict[str, Any]:
        """Parses a Python file using the built-in ast module."""
        try:
            content = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # Skip non-utf-8 files
            return {}
            
        try:
            tree = ast.parse(content, filename=str(file_path))
        except SyntaxError as e:
            logger.debug(f"Syntax error in {file_path}: {e}")
            return {}
            
        module_data = {
            "name": file_path.stem,
            "path": str(file_path),
            "docstring": ast.get_docstring(tree) or "",
            "classes": [],
            "functions": [],
            "imports": []
        }
        
        for node in ast.iter_child_nodes(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    module_data["imports"].append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    module_data["imports"].append(node.module)
            elif isinstance(node, ast.FunctionDef) or hasattr(ast, "AsyncFunctionDef") and isinstance(node, getattr(ast, "AsyncFunctionDef")):
                if not node.name.startswith("_"): # Skip private functions for docs by default
                    func_data = {
                        "name": node.name,
                        "docstring": ast.get_docstring(node) or "",
                        "args": [arg.arg for arg in node.args.args]
                    }
                    module_data["functions"].append(func_data)
            elif isinstance(node, ast.ClassDef):
                if not node.name.startswith("_"):
                    cls_data = {
                        "name": node.name,
                        "docstring": ast.get_docstring(node) or "",
                        "methods": []
                    }
                    for item in node.body:
                        if isinstance(item, ast.FunctionDef) or hasattr(ast, "AsyncFunctionDef") and isinstance(item, getattr(ast, "AsyncFunctionDef")):
                            if not item.name.startswith("_") or item.name == "__init__":
                                cls_data["methods"].append({
                                    "name": item.name,
                                    "docstring": ast.get_docstring(item) or "",
                                    "args": [arg.arg for arg in item.args.args]
                                })
                    module_data["classes"].append(cls_data)
                    
        return module_data
