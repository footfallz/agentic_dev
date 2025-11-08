# LangGraph Agent Architecture

## System Flow Diagram

```mermaid
graph TD
    Start([User Query]) --> Entry[Entry Point]
    Entry --> Search[Search Node]
    Search --> |Use Tavily Tool| TavilyFunc[search_tavily function]
    TavilyFunc --> |Load API Key| Env[.env file]
    TavilyFunc --> |API Call| TavilyAPI[Tavily API]
    TavilyAPI --> |Return Results| TavilyFunc
    TavilyFunc --> |ResearchSummary| Search
    Search --> |Update State| Respond[Respond Node]
    Respond --> |Format Results| Output[Formatted Response]
    Output --> End([End])
```

## State Management

```mermaid
stateDiagram-v2
    [*] --> AgentState
    AgentState --> messages: List of messages
    AgentState --> search_query: User query string
    AgentState --> search_results: ResearchSummary object
    
    state ResearchSummary {
        [*] --> title
        [*] --> key_points
        [*] --> sources
        [*] --> body
    }
```

## Module Dependencies

```mermaid
graph LR
    A[langgraph_agent.py] --> B[tavily_search.py]
    B --> C[Tavily API Client]
    B --> D[.env Configuration]
    A --> E[LangGraph Framework]
    A --> F[LangChain Core]
    
    style A fill:#e1f5ff
    style B fill:#fff3cd
    style C fill:#d4edda
    style D fill:#f8d7da
    style E fill:#e7e7ff
    style F fill:#e7e7ff
```

## Data Flow

```mermaid
sequenceDiagram
    participant User
    participant Agent
    participant SearchNode
    participant TavilyTool
    participant TavilyAPI
    participant RespondNode

    User->>Agent: Input Query
    Agent->>SearchNode: Process Query
    SearchNode->>TavilyTool: search_tavily(query)
    TavilyTool->>TavilyAPI: HTTP Request
    TavilyAPI-->>TavilyTool: JSON Response
    TavilyTool-->>SearchNode: ResearchSummary
    SearchNode->>RespondNode: State with Results
    RespondNode->>Agent: Formatted Response
    Agent-->>User: Display Results
```

## Component Architecture

```mermaid
classDiagram
    class AgentState {
        +List messages
        +str search_query
        +ResearchSummary search_results
    }
    
    class ResearchSummary {
        +str title
        +List~str~ key_points
        +List~str~ sources
        +str body
    }
    
    class SearchNode {
        +search_node(state) AgentState
    }
    
    class RespondNode {
        +respond_node(state) AgentState
    }
    
    class TavilyTool {
        +search_tavily(query, max_results) ResearchSummary
        +create_research_summary(query, response) ResearchSummary
    }
    
    AgentState --> ResearchSummary
    SearchNode --> TavilyTool
    SearchNode --> AgentState
    RespondNode --> AgentState
```

## Workflow Graph

```mermaid
flowchart TD
    A[START] --> B{Entry Point}
    B --> C[Search Node]
    C --> D{Search Success?}
    D -->|Yes| E[Update State with Results]
    D -->|No| F[Set Results to None]
    E --> G[Respond Node]
    F --> G
    G --> H[Format Response]
    H --> I[Add AI Message]
    I --> J[END]
    
    style A fill:#90EE90
    style J fill:#FFB6C1
    style C fill:#87CEEB
    style G fill:#DDA0DD
```

## Tool Integration

```mermaid
graph TB
    subgraph LangGraph Agent
        A[Agent Entry] --> B[Search Node]
        B --> C[Respond Node]
    end
    
    subgraph Reusable Tools
        D[search_tavily]
        E[create_research_summary]
    end
    
    subgraph External Services
        F[Tavily API]
        G[Environment Variables]
    end
    
    B -.->|imports| D
    D -.->|uses| E
    D -->|API call| F
    D -->|reads| G
    
    style A fill:#e1f5ff
    style B fill:#ffe1f5
    style C fill:#f5ffe1
    style D fill:#fff9e1
    style E fill:#fff9e1
    style F fill:#e1ffe1
    style G fill:#ffe1e1
```
