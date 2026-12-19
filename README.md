# Agentic Research Assistant

An autonomous AI agent for scientific literature retrieval, knowledge discovery,
relationship extraction, and evidence-based report generation.

The project explores how Large Language Models (LLMs) can autonomously retrieve,
analyze, and synthesize unstructured scientific information through iterative
research workflows.

## Features

- Autonomous tool selection and query generation
- Multi-source scientific literature retrieval (arXiv and Europe PMC)
- Iterative research workflows powered by LangGraph
- Structured entity and relationship extraction
- Evidence validation against retrieved abstracts
- Source URL verification
- Research report generation in Markdown and JSON
- Experimental comparison with a keyword-based baseline
- Unit testing with pytest

## Architecture

```mermaid
flowchart TD
    A[Research Question] --> B[LLM Agent]
    B --> C{Tool Call?}
    C -->|Yes| D[Tool Execution]
    D --> E[arXiv]
    D --> F[Europe PMC]
    E --> G[Retrieved Documents]
    F --> G
    G --> B
    C -->|No| H[Research Report]
    H --> I[Relationship Extraction]
    G --> I
    I --> J[Evidence Validation]
    J --> K[Markdown and JSON Export]
```

The agent dynamically selects research tools, formulates search queries,
and decides whether additional retrieval is necessary before generating
a report.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | LLM and tool integration |
| LangGraph | Agent orchestration and state management |
| Google Gemini | Reasoning and structured information extraction |
| Pydantic | Structured output validation |
| arXiv API | Scientific literature retrieval |
| Europe PMC API | Life sciences literature retrieval |
| pytest | Unit testing |

## Installation

Clone this repository and open its root directory.

Python 3.12 is recommended.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```cmd
.venv\Scripts\activate.bat
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a template
and configure your Gemini API key.

## Usage

```bash
python main.py
```

Example research questions:

- How can reinforcement learning be combined with model predictive control?
- How do vision transformers differ from convolutional neural networks?
- What methods are used to detect microplastics in water?

Research outputs are automatically saved in the `outputs/` directory.

## Relationship Extraction

The application extracts semantic relationships in the form of
subject-predicate-object triplets.

Each relationship includes a source identifier, a supporting excerpt,
and the corresponding publication URL.

The validation module checks whether the cited source exists and whether
the supporting excerpt appears in the retrieved abstract.

## Evaluation

An exploratory benchmark was conducted on two research questions,
comparing autonomous agentic retrieval against predefined keyword queries.

| Metric | Baseline | Agent |
|---|---:|---:|
| Retrieved documents | 10 | 10 |
| Keyword match rate | 80% | 90% |
| Validated relationships | 8 | 10 |
| Evidence validation rate | 88.9% | 90.9% |
| Average runtime | 3.10 s | 10.43 s |
| Research tool calls | 2 | 2 |

In this benchmark, the agent extracted 25% more validated relationships
with the same number of research tool calls, at the cost of increased
execution time.

The benchmark is exploratory. Keyword matching is used as a relevance
proxy, and runtime measurements include different processing stages.

To reproduce the benchmark:

```bash
python -m evaluation.benchmark
```

Detailed results are available in [evaluation/results.json](evaluation/results.json).

## Testing

```bash
python -m pytest -v
```

The unit tests cover valid evidence, unknown sources, fabricated evidence,
and empty evidence.

## Limitations

- Analysis is limited to retrieved scientific abstracts.
- Evidence matching does not guarantee semantic or scientific correctness.
- Extracted relationships may omit important experimental conditions.
- Retrieval coverage depends on external APIs.
- The evaluation uses a limited number of research questions.
- Results may vary across model versions and executions.

## Future Work

- Knowledge graph construction
- Full-text document analysis
- Semantic evidence verification
- Extended quantitative evaluation
- Additional research tools and data sources
- Interactive research interface
