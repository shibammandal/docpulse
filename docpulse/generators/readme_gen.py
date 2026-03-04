import os
from pathlib import Path
from typing import Dict, Any

from ..utils.template_engine import render_template
from ..utils.logger import get_logger

logger = get_logger(__name__)

def generate_readme(project_data: Dict[str, Any], config: Dict[str, Any]):
    """Generates the main README.md for the project."""
    repo_root = Path(os.getcwd())
    readme_path = repo_root / "README.md"
    
    context = {
        "project": project_data,
        "config": config,
        "author": "Shibam"
    }
    
    content = render_template("readme.md.j2", context)
    
    if content:
        readme_path.write_text(content, encoding="utf-8")
        logger.info(f"Main README.md auto-generated at {readme_path}")
    else:
        logger.warning("README template rendered empty.")
