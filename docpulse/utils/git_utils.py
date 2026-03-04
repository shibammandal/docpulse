import git
from pathlib import Path
from typing import List

def get_git_repo(path: str = ".") -> git.Repo:
    try:
        return git.Repo(path, search_parent_directories=True)
    except git.InvalidGitRepositoryError:
        return None

def get_changed_files(repo: git.Repo) -> List[str]:
    """Get list of changed files (unstaged + staged)."""
    if not repo:
        return []
        
    changed = []
    # unstaged
    for item in repo.index.diff(None):
        changed.append(item.a_path)
    # staged
    for item in repo.index.diff("HEAD"):
        changed.append(item.a_path)
    # untracked
    changed.extend(repo.untracked_files)
    
    return list(set(changed))

def get_author() -> str:
    """Gets the configured git author."""
    try:
        repo = get_git_repo()
        if repo:
            reader = repo.config_reader()
            return reader.get_value("user", "name", default="Shibam")
    except Exception:
        pass
    return "Shibam"
