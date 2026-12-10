# Claude Certified Architect — Study Repo

Python examples organized by exam topic area. See if this update goes. 

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ant auth login   # or: export ANTHROPIC_API_KEY=sk-ant-...
```

## Topics

| Dir | Area | Key concepts |
|-----|------|-------------|
| `01-fundamentals/` | Messages API | Models, tokens, roles, stop reasons |
| `02-tool-use/` | Function calling | Tool definitions, loops, Tool Runner |
| `03-agents/` | Agents | Manual loop, thinking, effort |
| `04-caching/` | Prompt caching | Prefix stability, breakpoints, hit rate |
| `05-streaming/` | Streaming | Stream helper, long outputs, timeout avoidance |
| `06-structured-outputs/` | Structured outputs | `output_config.format`, strict schemas |
| `07-architecture/` | Production patterns | Batching, multi-model, cost optimization |

## Default model

All examples use `claude-opus-5-5` with adaptive thinking unless noted.
