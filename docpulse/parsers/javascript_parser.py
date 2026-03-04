import re
from pathlib import Path
from typing import Dict, Any

from .base_parser import BaseParser
from ..utils.logger import get_logger

logger = get_logger(__name__)

class JavascriptParser(BaseParser):
    def parse(self, file_path: Path) -> Dict[str, Any]:
        """A simple RegExp-based parser for JS/TS."""
        try:
            content = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return {}
            
        module_data = {
            "name": file_path.stem,
            "path": str(file_path),
            "docstring": "",
            "classes": [],
            "functions": [],
            "imports": []
        }
        
        # Extremely basic naive parsing for demo purposes (can be expanded later)
        # Find imports
        import_pattern = re.compile(r'import\s+.*?\s+from\s+[\'"](.*?)[\'"]', re.MULTILINE)
        module_data["imports"] = import_pattern.findall(content)
        
        # Find classes
        class_pattern = re.compile(r'(?:export\s+)?class\s+(\w+)\s*{', re.MULTILINE)
        for match in class_pattern.finditer(content):
            cls_name = match.group(1)
            module_data["classes"].append({
                "name": cls_name,
                "docstring": "Parsed JavaScript Class",
                "methods": []
            })
            
        # Find functions
        func_pattern = re.compile(r'(?:export\s+)?function\s+(\w+)\s*\((.*?)\)', re.MULTILINE)
        for match in func_pattern.finditer(content):
            func_name = match.group(1)
            args = [a.strip() for a in match.group(2).split(",") if a.strip()]
            module_data["functions"].append({
                "name": func_name,
                "docstring": "Parsed JavaScript Function",
                "args": args
            })
            
        # Find arrow functions (const foo = () => {})
        arrow_func_pattern = re.compile(r'(?:export\s+)?const\s+(\w+)\s*=\s*(?:async\s*)?\((.*?)\)\s*=>', re.MULTILINE)
        for match in arrow_func_pattern.finditer(content):
            func_name = match.group(1)
            args = [a.strip() for a in match.group(2).split(",") if a.strip()]
            module_data["functions"].append({
                "name": func_name,
                "docstring": "Parsed Arrow Function",
                "args": args
            })
            
        return module_data
