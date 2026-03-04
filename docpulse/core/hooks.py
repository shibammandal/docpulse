import os
from pathlib import Path
from ..utils.logger import get_logger

logger = get_logger(__name__)

PRE_COMMIT_HOOK = """#!/bin/sh
# DocPulse Pre-Commit Hook
# Auto-generates documentation before commit if tracked files are modified

echo "[DocPulse] Checking for documentation updates..."
python -m docpulse generate

# Add any changed generated docs to the commit
git add docs/ README.md >/dev/null 2>&1 || true
"""

def install_git_hooks(repo_path: str = ".") -> bool:
    """Installs a pre-commit hook to trigger DocPulse generation."""
    try:
        git_dir = Path(repo_path) / ".git"
        if not git_dir.exists() or not git_dir.is_dir():
            logger.error(f"No .git directory found in {repo_path}")
            return False
            
        hooks_dir = git_dir / "hooks"
        hooks_dir.mkdir(exist_ok=True)
        
        pre_commit_path = hooks_dir / "pre-commit"
        
        # Write the hook script
        with open(pre_commit_path, "w", encoding="utf-8") as f:
            f.write(PRE_COMMIT_HOOK)
            
        # Make it executable (Linux/macOS)
        try:
            os.chmod(pre_commit_path, 0o755)
        except Exception as e:
            logger.debug(f"Could not change permissions (likely Windows): {e}")
            
        logger.info(f"Successfully installed Git hooks at {pre_commit_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to install git hooks: {e}")
        return False
