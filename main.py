from langchain_core.messages import HumanMessage
from langgraph.errors import GraphRecursionError

import json

from src.agent import agent
from src.extraction import extract_relations
from src.reporting import save_report


def main():

    question = input("Enter your research question: ")

    try:
        result = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ],
                "papers": []
            },
            config={"recursion_limit": 12}
        )

        print("\n" + "=" * 60)
        print("RESEARCH REPORT")
        print("=" * 60 + "\n")

        print(result["messages"][-1].text)
        
        print("\nEXTRACTED RELATIONSHIPS\n")

        relationships = extract_relations(
            question,
            result["papers"]
        )

        print(json.dumps(
            relationships,
            indent=4,
            ensure_ascii=False
        ))
        
        output_dir = save_report(
            question=question,
            report=result["messages"][-1].text,
            papers=result["papers"],
            relationships=relationships
        )

        print(f"\nResearch results saved to: {output_dir}")

    except GraphRecursionError:
        print("Research stopped: maximum number of steps reached.")


if __name__ == "__main__":
    main()