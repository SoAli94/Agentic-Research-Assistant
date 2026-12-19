import json
import re
import time

from pathlib import Path
from langchain_core.messages import HumanMessage

from src.agent import agent
from src.tools import search_arxiv, search_europe_pmc
from src.extraction import extract_relations


CASES = [
    {
        "question": (
            "How can reinforcement learning be combined "
            "with model predictive control?"
        ),
        "tool": search_arxiv,
        "query": (
            'all:"reinforcement learning" '
            'AND all:"model predictive control"'
        ),
        "keywords": [
            ["reinforcement learning", "RL"],
            ["model predictive control", "MPC"]
        ]
    },
    {
        "question": (
            "What methods are used to detect "
            "microplastics in water?"
        ),
        "tool": search_europe_pmc,
        "query": "microplastics AND water AND detection",
        "keywords": [
            ["microplastic", "microplastics"],
            ["water", "wastewater"],
            ["detection", "identification", "quantification"]
        ]
    }
]


def keyword_match(paper, keyword_groups):

    text = (
        paper.get("title", "") + " "
        + paper.get("abstract", "")
    ).lower()

    text = " ".join(text.split())

    return all(
        any(
            re.search(
                r"\b" + re.escape(keyword.lower()) + r"\b",
                text
            )
            for keyword in group
        )
        for group in keyword_groups
    )


def evaluate(question, papers, keywords):

    unique_papers = list({
        paper["url"]: paper
        for paper in papers
        if paper.get("url") and paper.get("abstract")
    }.values())

    matching = sum(
        keyword_match(paper, keywords)
        for paper in unique_papers
    )

    extraction = extract_relations(
        question,
        unique_papers
    )

    valid = len(extraction["relations"])
    rejected = extraction["rejected_relations"]

    total_relations = valid + rejected

    return {
        "unique_documents": len(unique_papers),

        "keyword_matching_documents": matching,

        "keyword_match_rate": round(
            matching / len(unique_papers), 3
        ) if unique_papers else None,

        "validated_relations": valid,

        "rejected_relations": rejected,

        "evidence_validation_rate": round(
            valid / total_relations, 3
        ) if total_relations else None
    }


def run_benchmark():

    results = []

    for case in CASES:

        question = case["question"]

        print(f"\nResearch question: {question}")

        # Baseline: fixed keyword search

        start = time.perf_counter()

        baseline_papers = case["tool"](
            case["query"],
            max_results=5
        )

        baseline_metrics = evaluate(
            question,
            baseline_papers,
            case["keywords"]
        )

        baseline_metrics["tool_calls"] = 1

        baseline_metrics["runtime_seconds"] = round(
            time.perf_counter() - start, 2
        )

        time.sleep(3)

        # Agent: autonomous research

        start = time.perf_counter()

        result = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ],
                "papers": []
            },
            config={"recursion_limit": 12}
        )

        agent_metrics = evaluate(
            question,
            result["papers"],
            case["keywords"]
        )

        agent_metrics["tool_calls"] = sum(
            len(getattr(message, "tool_calls", []))
            for message in result["messages"]
        )

        agent_metrics["runtime_seconds"] = round(
            time.perf_counter() - start, 2
        )

        comparison = {
            "question": question,
            "baseline": baseline_metrics,
            "agent": agent_metrics
        }

        results.append(comparison)

        print(json.dumps(comparison, indent=4))

    output_path = Path(__file__).parent / "results.json"

    output_path.write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )

    print(f"\nResults saved to {output_path}")


if __name__ == "__main__":
    run_benchmark()