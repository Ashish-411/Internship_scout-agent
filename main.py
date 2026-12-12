# main.py
import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from src.agent import create_agent

# Initialize Rich console for beautiful terminal output
console = Console()

def main():
    # 1. Print a nice welcome banner
    console.print(Panel.fit(
        "[bold blue] Internship Scout & Intel Agent [/bold blue]\n"
        "[dim]Powered by smolagents & local Ollama[/dim]", 
        border_style="green"
    ))
    
    # 2. Initialize the agent (this might take a few seconds to load the model)
    console.print("[yellow]Loading AI model...[/yellow]")
    agent = create_agent()
    console.print("[bold green]Model loaded successfully![/bold green]\n")
    
    # 3. Main interaction loop
    while True:
        # Get user input
        user_input = Prompt.ask(
            "[bold cyan]What kind of internships are you looking for?[/bold cyan]\n"
            "[dim](e.g., 'Remote Next.js internships in Europe', or type 'exit')[/dim]"
        )
        
        if user_input.lower() in ['exit', 'quit', 'q']:
            console.print("[yellow]Goodbye! Happy job hunting! 👋[/yellow]")
            break
            
        # Define the specific task for the agent
        task_prompt = f"""
        Search the web for: {user_input}.
        
        Your goal:
        1. Find exactly 3 relevant internship opportunities.
        2. For each opportunity, find the Company Name, Role Title, Application Link, and a brief summary of their core tech stack.
        3. Format the final output as a clean, well-structured Markdown report.
        
        Do not write any conversational filler. Just output the final Markdown report.
        """
        
        console.print("\n[bold magenta] Agent is thinking, searching, and writing code...[/bold magenta]\n")
        
        try:
            # Run the agent
            result = agent.run(task_prompt)
            
            # Display the result beautifully in the terminal
            console.print(Panel(
                Markdown(result), 
                title="📋 [bold]Final Internship Report[/bold]", 
                border_style="green",
                padding=(1, 2)
            ))
            
            # Save the result to the output folder
            os.makedirs("output", exist_ok=True)
            filename = "output/latest_report.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(result)
                
            console.print(f"\n[dim]✅ Report successfully saved to [bold]{filename}[/bold][/dim]\n")
            
        except Exception as e:
            console.print(f"\n[bold red]❌ An error occurred:[/bold red] {e}\n")
            console.print("[dim]Tip: If the model failed to write code, try restarting or using a larger model like qwen2.5-coder.[/dim]\n")

if __name__ == "__main__":
    main()