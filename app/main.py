import os
import questionary
from rich.console import Console
from rich.panel import Panel
from rich.live import Live
from rich.spinner import Spinner
from rich.markdown import Markdown

# Import our existing logic
from app.ingest import ingest_repository
from app.index import create_index
from app.retrieve import get_context
from app.rag import generate_answer, generate_optimization 

console = Console()

def show_banner():
    console.print(Panel.fit(
        "[bold cyan]DevIntel[/bold cyan]\n[dim]Developer-Level Code Intelligence[/dim]",
        border_style="blue"
    ))

def interactive_index():
    repo_path = questionary.path(
        "Enter the path to the Python repository you want to index:",
        default=os.getcwd(),
        only_directories=True
    ).ask()

    if repo_path:
        with console.status("[bold green]Analyzing and Indexing repository...") as status:
            try:
                symbols = ingest_repository(repo_path)
                create_index(symbols)
                console.print(f"[bold green]✓ Successfully indexed {len(symbols)} symbols![/bold green]")
            except Exception as e:
                console.print(f"[bold red]Error during indexing: {e}[/bold red]")

def interactive_ask():
    # Check if index exists first
    if not os.path.exists("data/faiss.index"):
        console.print("[yellow]⚠ No index found. Please index a repository first.[/yellow]")
        return

    query = questionary.text("What would you like to know about the codebase?").ask()

    if query:
        with Live(Spinner("dots", text="Searching and Reasoning..."), refresh_per_second=10) as live:
            try:
                context = get_context(query)
                answer = generate_answer(query, context)
                live.update(Panel(answer, title="[bold green]DevIntel Analysis[/bold green]", border_style="green"))
            except Exception as e:
                live.update(f"[bold red]Error: {e}[/bold red]")

def interactive_optimize():
    if not os.path.exists("data/faiss.index"):
        console.print("[yellow]⚠ No index found. Please index a repository first.[/yellow]")
        return

    target = questionary.text(
        "Which function or module would you like to optimize?",
        instruction="e.g., 'the data processing loop' or 'the validate_token function'"
    ).ask()

    if target:
        with Live(Spinner("dots", text="Analyzing for bottlenecks and refactoring..."), refresh_per_second=10) as live:
            try:
                # We retrieve context based on the target area
                context = get_context(target)
                # Use the new optimization-specific RAG function
                answer = generate_optimization(target, context)
                
                # Use Markdown rendering for better code block display in terminal
                live.update(Panel(Markdown(answer), title="[bold gold1]Optimal Code Suggestion[/bold gold1]", border_style="yellow"))
            except Exception as e:
                live.update(f"[bold red]Error: {e}[/bold red]")

def main():
    # Clear terminal for a clean start
    os.system('cls' if os.name == 'nt' else 'clear')
    show_banner()
    
    while True:
        action = questionary.select(
            "What would you like to do?",
            choices=[
                "Index a Repository",
                "Ask a Question (General Q&A)",
                "Suggest Code Optimization (Refactor)",
                "Exit"
            ]
        ).ask()

        if action == "Index a Repository":
            interactive_index()
        elif action == "Ask a Question (General Q&A)":
            interactive_ask()
        elif action == "Suggest Code Optimization (Refactor)":
            interactive_optimize()
        else:
            console.print("[italic]Happy Coding! Goodbye.[/italic]")
            break

if __name__ == "__main__":
    main()