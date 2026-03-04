import pytest
from pathlib import Path
from docpulse.core.analyzer import CodeAnalyzer

def test_analyzer(tmp_path):
    # Setup dummy source directory
    src_dir = tmp_path / "src"
    src_dir.mkdir()
    
    (src_dir / "app.py").write_text("def run(): pass")
    (src_dir / "utils.js").write_text("function add(a, b) { return a+b; }")
    
    config = {
        "source_dirs": [str(src_dir)],
        "ignore_patterns": []
    }
    
    analyzer = CodeAnalyzer(config)
    data = analyzer.analyze()
    
    assert data["overall_stats"]["files_parsed"] == 2
    assert len(data["modules"]) == 2
    assert data["overall_stats"]["functions"] == 2
    
    module_names = [m["name"] for m in data["modules"]]
    assert "app" in module_names
    assert "utils" in module_names
