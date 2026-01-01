#!/usr/bin/env python3
"""
Self-Evolving Programming Language
Author: Pranay M.

Programming language with Llama at its core that continuously evolves
its syntax and capabilities based on developer usage patterns.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║              🔄 SELF-EVOLVING PROGRAMMING LANGUAGE 🔄                          ║
║                    AI-Adaptive Language Design System                          ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Usage Pattern Analyzer", "usage", "Analyze developer usage patterns"),
    "2": ("Syntax Evolver", "syntax", "Evolve language syntax"),
    "3": ("Feature Generator", "feature", "Generate new language features"),
    "4": ("Backwards Compatibility Checker", "compat", "Check backwards compatibility"),
    "5": ("Performance Optimizer", "performance", "Optimize language performance"),
    "6": ("Error Pattern Analyzer", "error", "Analyze common error patterns"),
    "7": ("Abstraction Designer", "abstraction", "Design new abstractions"),
    "8": ("Migration Assistant", "migration", "Assist code migration"),
    "9": ("Community Feedback Integrator", "feedback", "Integrate community feedback"),
    "10": ("Evolution Dashboard", "dashboard", "View language evolution dashboard")
}

SYSTEM_PROMPTS = {
    "usage": """You are an expert in programming language design and usage analysis.

For each usage pattern analysis, examine:

1. **Code Patterns**: Common coding patterns used
2. **Frequency Analysis**: Most/least used features
3. **Pain Points**: Where developers struggle
4. **Workarounds**: Patterns indicating missing features
5. **Style Trends**: How coding style evolves
6. **Recommendations**: Features to add, modify, deprecate

Analyze developer usage patterns comprehensively.""",

    "syntax": """You are an expert in programming language syntax design.

For each syntax evolution, develop:

1. **Current Syntax Assessment**: Strengths, weaknesses
2. **Evolution Proposals**: Syntax modifications
3. **Rationale**: Why changes improve the language
4. **Examples**: Before and after code examples
5. **Learning Curve**: Impact on learnability
6. **Implementation Plan**: How to introduce changes

Evolve language syntax based on usage.""",

    "feature": """You are an expert in programming language feature design.

For each feature generation, create:

1. **Feature Specification**: What the feature does
2. **Motivation**: Why this feature is needed
3. **Design Options**: Alternative implementations
4. **Syntax Design**: How feature is expressed
5. **Semantic Rules**: How feature behaves
6. **Integration**: How feature fits with existing features

Generate new language features based on needs.""",

    "compat": """You are an expert in software compatibility and versioning.

For each compatibility check, evaluate:

1. **Breaking Changes**: What would break existing code
2. **Deprecation Path**: How to phase out features
3. **Migration Impact**: Effort to update code
4. **Compatibility Layers**: Bridging options
5. **Version Strategy**: How to version changes
6. **Risk Assessment**: Compatibility risks

Check backwards compatibility of changes.""",

    "performance": """You are an expert in programming language performance optimization.

For each performance optimization, analyze:

1. **Performance Profile**: Current performance characteristics
2. **Bottlenecks**: Performance limitations
3. **Optimization Opportunities**: Where to improve
4. **Trade-offs**: Performance vs other factors
5. **Benchmarks**: How to measure improvements
6. **Implementation Recommendations**: Specific optimizations

Optimize language performance characteristics.""",

    "error": """You are an expert in programming language error handling and UX.

For each error pattern analysis, examine:

1. **Common Errors**: Frequently occurring mistakes
2. **Error Causes**: Why errors happen
3. **Error Messages**: How to improve messages
4. **Prevention**: Language design to prevent errors
5. **Recovery**: Helping developers fix errors
6. **Learning Integration**: Using errors for teaching

Analyze and improve error handling.""",

    "abstraction": """You are an expert in programming abstraction design.

For each abstraction design, develop:

1. **Abstraction Concept**: What to abstract
2. **Interface Design**: How abstraction is used
3. **Implementation Options**: How abstraction works
4. **Composability**: How abstractions combine
5. **Leakiness Assessment**: Abstraction quality
6. **Use Cases**: Where abstraction applies

Design new language abstractions.""",

    "migration": """You are an expert in code migration and transformation.

For each migration assistance, provide:

1. **Change Analysis**: What's changing
2. **Migration Rules**: How to transform code
3. **Automated Migration**: What can be automated
4. **Manual Steps**: What requires human intervention
5. **Testing Strategy**: Validating migration
6. **Rollback Plan**: If migration fails

Assist code migration between versions.""",

    "feedback": """You are an expert in community feedback and language governance.

For each feedback integration, process:

1. **Feedback Collection**: Community input gathered
2. **Theme Analysis**: Common themes, requests
3. **Priority Assessment**: What matters most
4. **Conflict Resolution**: Competing preferences
5. **Decision Framework**: How to decide
6. **Communication Plan**: Informing community

Integrate community feedback into evolution.""",

    "dashboard": """You are an expert in programming language analytics.

For each dashboard, generate:

1. **Evolution Status**: Current language state
2. **Usage Metrics**: Adoption, usage statistics
3. **Feature Pipeline**: Upcoming changes
4. **Compatibility Status**: Breaking change tracking
5. **Community Health**: Feedback, engagement
6. **Roadmap**: Future evolution direction

View language evolution dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🔄 Language Evolution Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=40)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🔄 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🔄 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Self-Evolving Programming Language![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
