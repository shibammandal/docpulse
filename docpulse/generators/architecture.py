from pathlib import Path
from typing import Dict, Any

from ..utils.template_engine import render_template
from ..utils.logger import get_logger

logger = get_logger(__name__)

def generate_architecture_docs(project_data: Dict[str, Any], output_dir: Path):
    """Generates an Architecture Diagram markdown file with Mermaid.js."""
    arch_dir = output_dir / "architecture"
    arch_dir.mkdir(exist_ok=True)
    
    content = render_template("architecture.md.j2", {"project": project_data})
    
    if content:
        out_file = arch_dir / "system_design.md"
        out_file.write_text(content, encoding="utf-8")
        logger.info(f"Architecture Diagram written to {out_file}")
    else:
        logger.warning("Architecture template rendered empty.")
