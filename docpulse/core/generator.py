from typing import Dict, Any
from pathlib import Path

from ..utils.logger import get_logger
from .analyzer import CodeAnalyzer
from ..generators.api_docs import generate_api_docs
from ..generators.architecture import generate_architecture_docs
from ..generators.readme_gen import generate_readme
from ..generators.onboarding import generate_onboarding_guide

logger = get_logger(__name__)

def generate_docs(config: Dict[str, Any]) -> bool:
    """Orchestrates the entire documentation generation pipeline."""
    logger.info("DocPulse: Starting documentation synchronization...")
    
    # Ensure docs directory exists
    docs_dir = Path(config.get("docs_dir", "docs"))
    docs_dir.mkdir(exist_ok=True)
    
    try:
        # Step 1: Analyze Code
        analyzer = CodeAnalyzer(config)
        project_data = analyzer.analyze()
        
        # Add basic config metadata
        project_data["metadata"] = {
            "name": config.get("project_name", "Project"),
            "description": config.get("description", "")
        }
        
        generators_config = config.get("generators", {})
        
        # Step 2: Generate specific docs based on config
        if generators_config.get("api_docs", True):
            logger.info("Generating API Documentation...")
            generate_api_docs(project_data, docs_dir)
            
        if generators_config.get("architecture", True):
            logger.info("Generating Architecture Diagrams...")
            generate_architecture_docs(project_data, docs_dir)
            
        if generators_config.get("readme", True):
            logger.info("Generating README...")
            generate_readme(project_data, config)
            
        if generators_config.get("onboarding", False):
            logger.info("Generating Onboarding Guide...")
            generate_onboarding_guide(project_data, docs_dir)
            
        logger.info("DocPulse: Documentation synchronized successfully.")
        return True
        
    except Exception as e:
        logger.error(f"Failed to generate documentation: {e}")
        import traceback
        logger.debug(traceback.format_exc())
        return False
