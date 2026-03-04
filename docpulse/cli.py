import click
import os
import sys
from rich.console import Console
from rich.panel import Panel

from .config import load_config, save_config, DEFAULT_CONFIG
from .core.generator import generate_docs
from .core.watcher import start_watch
from .core.hooks import install_git_hooks

console = Console()

@click.group()
@click.version_option()
def cli():
    """DocPulse: Living documentation generator. Author: Shibam"""
    pass

@cli.command()
def init():
    """Initialize DocPulse configuration in the current directory."""
    config_path = "docpulse.yaml"
    if os.path.exists(config_path):
        console.print(f"[yellow]Configuration file {config_path} already exists.[/yellow]")
        return
    
    if save_config(DEFAULT_CONFIG, config_path):
        console.print(Panel(f"[green]Successfully initialized DocPulse![/green]\nCreated {config_path}", title="DocPulse Init"))
    else:
        console.print("[bold red]Failed to initialize DocPulse.[/bold red]")

@cli.command()
@click.option('--config', '-c', default='docpulse.yaml', help='Path to configuration file')
def generate(config):
    """Generate documentation based on the current codebase."""
    console.print("[cyan]Starting documentation generation...[/cyan]")
    conf = load_config(config)
    success = generate_docs(conf)
    if success:
        console.print(Panel("[bold green]Documentation successfully generated and synced![/bold green]", title="DocPulse Generate"))
    else:
        console.print("[bold red]Documentation generation failed.[/bold red]", err=True)
        sys.exit(1)

@cli.command()
@click.option('--config', '-c', default='docpulse.yaml', help='Path to configuration file')
def watch(config):
    """Watch codebase for changes and re-generate docs automatically."""
    conf = load_config(config)
    console.print("[cyan]Starting watcher... Press Ctrl+C to stop.[/cyan]")
    start_watch(conf)

@cli.command()
def install_hooks():
    """Install Git hooks for automatic documentation updates on commit."""
    if install_git_hooks():
        console.print("[green]Git hooks installed successfully. Docs will update automatically on commit.[/green]")
    else:
        console.print("[red]Failed to install Git hooks. Ensure you are in a git repository.[/red]")

if __name__ == '__main__':
    cli()
