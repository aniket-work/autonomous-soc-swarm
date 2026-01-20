import time
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.logging import RichHandler
import logging

from src.agents import NetworkAgent, IdentityAgent, ThreatIntelAgent, CoordinatorAgent
from src.data_generator import LogGenerator

# Setup
console = Console()
logging.basicConfig(level="NOTSET", format="%(message)s", datefmt="[%X]", handlers=[RichHandler(console=console, markup=True)])
log = logging.getLogger("rich")

def make_layout() -> Layout:
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="body", ratio=1),
        Layout(name="footer", size=3)
    )
    return layout

def main():
    console.clear()
    console.print(Panel("[bold cyan]Autonomous SOC Analyst Swarm[/bold cyan]", style="bold white"))
    time.sleep(1)

    # Initialize Agents
    network_agent = NetworkAgent("NetSec", "Network Security")
    identity_agent = IdentityAgent("IdAm", "Identity Access")
    intel_agent = ThreatIntelAgent("Intel", "Threat Intelligence")
    coordinator = CoordinatorAgent("Coord", "Coordinator")
    
    generator = LogGenerator()
    
    # Statistics
    stats = {"PROCESSED": 0, "THREATS": 0, "FALSE_POSITIVES": 0}
    
    table = Table(title="Live Incident Feed")
    table.add_column("Time", style="dim")
    table.add_column("Event", style="cyan")
    table.add_column("Verdict", justify="right")
    table.add_column("Action", justify="right", style="bold")

    with Live(table, refresh_per_second=4) as live:
        for incident in generator.generate_stream(count=15):
            stats["PROCESSED"] += 1
            time.sleep(0.5) # Simulate processing time
            
            # Agents Think
            votes = []
            votes.append(network_agent.analyze(incident))
            votes.append(identity_agent.analyze(incident))
            votes.append(intel_agent.analyze(incident))
            
            # Coordinator Decides
            decision = coordinator.aggregage_votes(votes)
            
            verdict_color = "green"
            if decision["final_verdict"] == "CRITICAL":
                verdict_color = "red"
                stats["THREATS"] += 1
            elif decision["final_verdict"] == "WARNING":
                verdict_color = "yellow"
                stats["FALSE_POSITIVES"] += 1 # Treating warnings as potential TPs/FPs mix for stats
                
            table.add_row(
                f"{time.strftime('%H:%M:%S')}",
                f"{incident['event_type']} from {incident['source_ip']}",
                f"[{verdict_color}]{decision['final_verdict']}[/{verdict_color}]",
                decision["action"]
            )
            
            if len(table.rows) > 10:
                table.rows.pop(0)

    # Final Summary
    console.print("\n[bold]Session Summary[/bold]")
    summary_table = Table()
    summary_table.add_column("Metric", style="cyan")
    summary_table.add_column("Value", style="magenta")
    
    summary_table.add_row("Total Events Processed", str(stats["PROCESSED"]))
    summary_table.add_row("Critical Threats Blocked", str(stats["THREATS"]))
    summary_table.add_row("Anomalies Flagged", str(stats["FALSE_POSITIVES"]))
    
    console.print(summary_table)

if __name__ == "__main__":
    main()
