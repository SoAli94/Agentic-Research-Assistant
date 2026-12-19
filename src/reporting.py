import json
import re

from datetime import datetime
from pathlib import Path


def validate_citations(report: str, papers: list[dict]) -> dict:

    source_urls = {
        paper["url"]
        for paper in papers
        if paper.get("url")
    }

    cited_urls = {
        url.rstrip(".,;")
        for url in re.findall(
            r'https?://[^\s<>\]\)]+',
            report
        )
    }

    valid = cited_urls & source_urls
    invalid = cited_urls - source_urls

    return {
        "valid_citations": sorted(valid),
        "unverified_citations": sorted(invalid),
        "citation_match_rate": round(
            len(valid) / len(cited_urls), 3
        ) if cited_urls else None
    }


def save_report(
    question: str,
    report: str,
    papers: list[dict],
    relationships: dict
):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    output_dir = Path("outputs") / timestamp
    output_dir.mkdir(parents=True, exist_ok=True)

    citations = validate_citations(report, papers)

    sources = {
        paper["url"]: {
            "title": paper.get("title"),
            "url": paper["url"],
            "published": paper.get("published"),
            "source": paper.get("source")
        }
        for paper in papers
        if paper.get("url")
    }

    data = {
        "question": question,
        "report": report,
        "sources": list(sources.values()),
        "relationships": relationships,
        "citation_validation": citations
    }

    json_path = output_dir / "report.json"

    json_path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    markdown_path = output_dir / "report.md"

    markdown = (
        f"# Research Report\n\n"
        f"**Research question:** {question}\n\n"
        f"{report}\n\n"
        f"## Extracted Relationships\n\n"
    )

    for relation in relationships["relations"]:

        markdown += (
            f"- **{relation['subject']}** "
            f"{relation['predicate']} "
            f"**{relation['object']}**\n"
            f"  - Evidence: {relation['evidence']}\n"
            f"  - Source: {relation['source_url']}\n\n"
        )

    markdown += (
        "## Citation Validation\n\n"
        f"- Matched source URLs: "
        f"{len(citations['valid_citations'])}\n"
        f"- Unverified source URLs: "
        f"{len(citations['unverified_citations'])}\n"
        f"- Citation match rate: "
        f"{citations['citation_match_rate']}\n"
    )

    markdown_path.write_text(
        markdown,
        encoding="utf-8"
    )

    return output_dir