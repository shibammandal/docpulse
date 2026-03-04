import pytest
from pathlib import Path
from docpulse.core.generator import generate_docs

def test_generate_docs(tmp_path):
    # Create fake project
    src_dir = tmp_path / "src"
    src_dir.mkdir()
    (src_dir / "main.py").write_text('def hello():\n    """Say hello"""\n    pass')
    
    docs_dir = tmp_path / "docs"
    
    config = {
        "project_name": "Test Project",
        "description": "Test description",
        "source_dirs": [str(src_dir)],
        "docs_dir": str(docs_dir),
        "generators": {
            "api_docs": True,
            "architecture": True,
            "readme": False,
            "onboarding": False
        },
        "ignore_patterns": []
    }
    
    success = generate_docs(config)
    assert success is True
    
    assert docs_dir.exists()
    assert (docs_dir / "api" / "reference.md").exists()
    assert (docs_dir / "architecture" / "system_design.md").exists()
    
    api_content = (docs_dir / "api" / "reference.md").read_text(encoding="utf-8")
    assert "Test Project" in api_content
    assert "hello" in api_content
