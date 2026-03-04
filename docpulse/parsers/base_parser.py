from abc import ABC, abstractmethod
from typing import Dict, Any
from pathlib import Path

class BaseParser(ABC):
    @abstractmethod
    def parse(self, file_path: Path) -> Dict[str, Any]:
        """Parse a source file and extract its structure (classes, functions, docs)."""
        pass
