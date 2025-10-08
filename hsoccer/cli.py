from __future__ import annotations
import typer
from rich import print

from .sim.server_api import SoccerServerClient, ConnectionConfig
from .perception.vision import parse_percepts
from .agents.baseline import policy

app = typer.Typer(help="Humanoid Soccer CLI (SimSpark/rcssserver3d stubs)")

@app.command()
def smoke(host: str = "127.0.0.1", port: int = 3100):
    """Connect to server (if running), read one message (stub), and print chosen action."""
    client = SoccerServerClient(ConnectionConfig(host=host, port=port))
    try:
        client.connect()
        print("[bold green]Connected.[/bold green] (protocol not fully implemented)")
        raw = client.recv_sexpr()
    except Exception as e:
        print(f"[yellow]Warning:[/yellow] {e}. Using dummy percepts.")
        raw = "(see (ball (pos 1 0 0)))"
    world = parse_percepts(raw)
    act = policy(world)
    print(f"Chosen action: {act}")

if __name__ == "__main__":
    app()
