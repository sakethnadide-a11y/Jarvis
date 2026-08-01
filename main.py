from rich.console import Console
from rich.panel import Panel
from datetime import datetime
console = Console()
hour = datetime.now().hour
if hour < 12:
	greeting = "Good Morning"
elif hour < 18:
	greeting = "Good Evening"
else:
	greeting = "Good Evening"
console.print(
    Panel.fit(
        f"""
    JARVIS
{greeting}, Saketh!

Status:
Python Loaded
Virtual Environment Active
Core Modules Ready

Waiting for initialization...
""",
        title="JARVIS v1.0",
   )
)
