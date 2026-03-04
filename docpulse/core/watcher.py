import time
from typing import Dict, Any
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from ..utils.logger import get_logger
from .generator import generate_docs

logger = get_logger(__name__)

class DocPulseEventHandler(FileSystemEventHandler):
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.last_run = time.time()
        self.debounce_seconds = 2.0
        
    def on_modified(self, event):
        if event.is_directory:
            return
            
        # Check against ignore patterns
        path_str = event.src_path
        if any(ignored in path_str for ignored in self.config.get('ignore_patterns', [])):
            return
            
        # Prevent running too frequently (debounce)
        current_time = time.time()
        if (current_time - self.last_run) < self.debounce_seconds:
            return
            
        self.last_run = current_time
        logger.info(f"File modified: {path_str}. Re-generating docs...")
        generate_docs(self.config)

def start_watch(config: Dict[str, Any], path: str = "."):
    """Watch the directory for file changes and trigger doc generation."""
    event_handler = DocPulseEventHandler(config)
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        logger.info("Watcher stopped.")
    observer.join()
