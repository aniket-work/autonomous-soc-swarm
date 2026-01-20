import base64
import requests
import os

# Create images directory if not exists
os.makedirs("images", exist_ok=True)

diagrams = {
    "title_diagram": """
    graph TD
    classDef highlight fill:#f96,stroke:#333,stroke-width:2px
    classDef agent fill:#bbf,stroke:#333,stroke-width:2px
    
    Start([Logs Stream]) --> Router{Event Type}
    Router --> |Network| NetAgent[Network Agent]:::agent
    Router --> |Identity| IdAgent[Identity Agent]:::agent
    Router --> |Threat Intel| IntelAgent[Intel Agent]:::agent
    
    NetAgent --> |Vote| Coord[Coordinator]:::highlight
    IdAgent --> |Vote| Coord
    IntelAgent --> |Vote| Coord
    
    Coord --> Decision{Verdict}
    Decision --> |High Risk| Block[Block IP]
    Decision --> |Medium Risk| Flag[Flag Manual Review]
    Decision --> |Low Risk| Safe[Allow]
    """,

    "architecture_diagram": """
    graph TB
        subgraph Data["Data Source"]
            Logs[Log Generator] --> |Stream| Swarm
        end
        
        subgraph SOC["Autonomous SOC Swarm"]
            Swarm[Input Handler]
            Swarm --> Network[Network Security Agent]
            Swarm --> Identity[Identity Access Agent]
            Swarm --> Intel[Threat Intel Agent]
            
            Network --> |Analysis| Coord[Coordinator]
            Identity --> |Analysis| Coord
            Intel --> |Analysis| Coord
        end
        
        subgraph Actions
            Coord --> |API| Firewall[Block IP]
            Coord --> |API| IAM[Disable User]
            Coord --> |API| Ticket[Jira Ticket]
        end
    """,

    "sequence_diagram": """
    sequenceDiagram
        participant Gen as LogGenerator
        participant Ag as Agents
        participant Coord as Coordinator
        participant Sys as System
        
        Gen->>Ag: New Event
        activate Ag
        Ag->>Coord: Submit Vote
        deactivate Ag
        
        activate Coord
        Coord->>Coord: Aggregate Votes
        Coord->>Sys: Execute Response
        deactivate Coord
        Sys-->>Coord: Confirmation
    """,

    "flow_diagram": """
    flowchart TD
    A[Start Event] --> B{Malicious?}
    B -- Yes --> C[Critical Alert]
    B -- No --> D{Anomalies?}
    
    D -- Net Spike --> E[Network Agent]
    D -- Travel --> F[Identity Agent]
    D -- Intel --> G[Intel Agent]
    
    E --> H[Consensus]
    F --> H
    G --> H
    
    H --> I{Score High?}
    I -- Yes --> J[Auto Block]
    I -- No --> K[Manual Review]
    """
}

for name, code in diagrams.items():
    print(f"Generating {name}...")
    encoded = base64.b64encode(code.encode()).decode()
    url = f"https://mermaid.ink/img/{encoded}?bgColor=white"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            with open(f"images/{name}.png", 'wb') as f:
                f.write(response.content)
            print(f"Saved images/{name}.png")
        else:
            print(f"Failed to generate {name}: {response.status_code}")
    except Exception as e:
        print(f"Error generating {name}: {e}")

# Verify
files = os.listdir("images")
print(f"Generated images: {files}")
if len(files) < 4:
    print("WARNING: Some images failed to generate.")
