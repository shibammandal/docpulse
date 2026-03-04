import pytest
from pathlib import Path
from docpulse.parsers.python_parser import PythonParser
from docpulse.parsers.javascript_parser import JavascriptParser

def test_python_parser(tmp_path):
    # Create a dummy python file
    p = tmp_path / "dummy.py"
    p.write_text('''
"""Module docstring"""
import os
from pathlib import Path

class MyClass:
    """Class docstring"""
    def __init__(self):
        pass
        
    def my_method(self, arg1, arg2):
        """Method docstring"""
        return arg1 + arg2

def my_function(x):
    """Function docstring"""
    return x * 2
''')
    
    parser = PythonParser()
    data = parser.parse(p)
    
    assert data["name"] == "dummy"
    assert "Module docstring" in data["docstring"]
    assert "os" in data["imports"]
    assert "pathlib" in data["imports"]
    
    assert len(data["classes"]) == 1
    assert data["classes"][0]["name"] == "MyClass"
    assert "Class docstring" in data["classes"][0]["docstring"]
    assert len(data["classes"][0]["methods"]) == 2
    
    assert len(data["functions"]) == 1
    assert data["functions"][0]["name"] == "my_function"

def test_javascript_parser(tmp_path):
    p = tmp_path / "dummy.js"
    p.write_text('''
import { foo } from "bar";

export class MyJSClass {
    constructor() {}
}

export function myJSFunction(a, b) {
    return a + b;
}

const arrowFunc = (x) => { return x; }
''')

    parser = JavascriptParser()
    data = parser.parse(p)
    
    assert data["name"] == "dummy"
    assert "bar" in data["imports"][0]
    
    assert len(data["classes"]) == 1
    assert data["classes"][0]["name"] == "MyJSClass"
    
    # regex parser captures both standard functions and arrow functions
    assert len(data["functions"]) == 2
    func_names = [f["name"] for f in data["functions"]]
    assert "myJSFunction" in func_names
    assert "arrowFunc" in func_names
