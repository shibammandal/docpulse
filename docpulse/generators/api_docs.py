from pathlib import Path
from typing import Dict, Any

from ..utils.template_engine import render_template
from ..utils.logger import get_logger

logger = get_logger(__name__)

def generate_api_docs(project_data: Dict[str, Any], output_dir: Path):
    """Generates API documentation markdown files."""
    api_dir = output_dir / "api"
    api_dir.mkdir(exist_ok=True)
    
    # Generate main API index or single file
    content = render_template("api_doc.md.j2", {"project": project_data})
    
    if content:
        out_file = api_dir / "reference.md"
        out_file.write_text(content, encoding="utf-8")
        logger.info(f"API Docs written to {out_file}")
    else:
        logger.warning("API Docs template rendered empty.")
