import os
from pathlib import Path
from typing import Dict, Any, List

from ..utils.logger import get_logger
from ..parsers.python_parser import PythonParser
from ..parsers.javascript_parser import JavascriptParser

logger = get_logger(__name__)

class CodeAnalyzer:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.parsers = {
            ".py": PythonParser(),
            ".js": JavascriptParser(),
            ".ts": JavascriptParser(),
            ".jsx": JavascriptParser(),
            ".tsx": JavascriptParser(),
        }

    def analyze(self) -> Dict[str, Any]:
        """Analyzes all source files and produces a structured AST/Summary."""
        logger.info("Analyzing codebase...")
        source_dirs = self.config.get("source_dirs", ["src"])
        ignore_patterns = self.config.get("ignore_patterns", [])
        
        project_data = {
            "modules": [],
            "dependencies": set(),
            "overall_stats": {"files_parsed": 0, "classes": 0, "functions": 0}
        }
        
        for p in source_dirs:
            p_path = Path(p)
            if not p_path.exists():
                logger.warning(f"Source directory {p} does not exist.")
                continue
                
            for file_path in p_path.rglob("*"):
                if file_path.is_file():
                    path_str = str(file_path)
                    
                    # Check ignores
                    if any(ignored in path_str for ignored in ignore_patterns):
                        continue
                        
                    ext = file_path.suffix
                    if ext in self.parsers:
                        parser = self.parsers[ext]
                        try:
                            module_data = parser.parse(file_path)
                            if module_data:
                                project_data["modules"].append(module_data)
                                project_data["overall_stats"]["files_parsed"] += 1
                                project_data["overall_stats"]["classes"] += len(module_data.get("classes", []))
                                project_data["overall_stats"]["functions"] += len(module_data.get("functions", []))
                                
                                # Gather dependencies for architecture diagrams
                                for imp in module_data.get("imports", []):
                                    project_data["dependencies"].add(imp)
                        except Exception as e:
                            logger.error(f"Failed to parse {file_path}: {e}")
                            
        # Convert set to list for JSON serialization if needed
        project_data["dependencies"] = list(project_data["dependencies"])
        logger.info(f"Analysis complete. Parsed {project_data['overall_stats']['files_parsed']} files.")
        return project_data
