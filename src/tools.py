import requests
import xml.etree.ElementTree as ET


def search_arxiv(query: str, max_results: int = 5) -> list[dict]:
    """
    Search scientific papers on arXiv.

    Args:
        query: arXiv search query using fields such as all:,
            ti: (title), or abs: (abstract), combined with AND or OR.
        max_results: Maximum number of papers to retrieve, between 1 and 5.

    Returns:
        Papers with titles, abstracts, publication dates and source URLs.
    """

    url = "https://export.arxiv.org/api/query"

    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance"
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    root = ET.fromstring(response.content)

    namespace = {"atom": "http://www.w3.org/2005/Atom"}

    papers = []

    for entry in root.findall("atom:entry", namespace):
        paper = {
            "title": entry.findtext(
                "atom:title", "", namespace
            ).strip(),

            "abstract": entry.findtext(
                "atom:summary", "", namespace
            ).strip(),

            "url": entry.findtext(
                "atom:id", "", namespace
            ),

            "published": entry.findtext(
                "atom:published", "", namespace
            ),
            "source": "arXiv"
        }

        papers.append(paper)

    return papers

def search_europe_pmc(
    query: str,
    max_results: int = 5
) -> list[dict]:
    """
    Search scientific literature on Europe PMC.

    Args:
        query: Search terms related to biology, medicine,
            health, nutrition or life sciences.
        max_results: Maximum number of papers, between 1 and 5.

    Returns:
        Papers with titles, abstracts, publication dates
        and source URLs.
    """

    max_results = max(1, min(max_results, 5))

    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

    params = {
        "query": f"({query}) AND HAS_ABSTRACT:Y",
        "resultType": "core",
        "format": "json",
        "pageSize": max_results
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    papers = []

    for entry in data.get("resultList", {}).get("result", []):

        source = entry.get("source")
        paper_id = entry.get("id")

        paper = {
            "title": entry.get("title", ""),
            "abstract": entry.get("abstractText", ""),
            "published": entry.get(
                "firstPublicationDate",
                entry.get("pubYear", "")
            ),
            "url": f"https://europepmc.org/article/{source}/{paper_id}",
            "source": "Europe PMC"
        }

        papers.append(paper)

    return papers