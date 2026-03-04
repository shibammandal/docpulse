from pathlib import Path
from typing import Dict, Any

from ..utils.template_engine import render_template
from ..utils.logger import get_logger

logger = get_logger(__name__)

def generate_onboarding_guide(project_data: Dict[str, Any], output_dir: Path):
    """Generates a developer onboarding guide."""
    onb_dir = output_dir / "onboarding"
    onb_dir.mkdir(exist_ok=True)
    
    content = render_template("onboarding.md.j2", {"project": project_data})
    
    if content:
        out_file = onb_dir / "getting_started.md"
        out_file.write_text(content, encoding="utf-8")
        logger.info(f"Onboarding Guide written to {out_file}")
    else:
        logger.warning("Onboarding template rendered empty.")
