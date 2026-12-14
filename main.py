import argparse
from dataclasses import asdict, is_dataclass

from dotenv import load_dotenv

load_dotenv()

from core.build_graph import build_graph
from core.state import ResearchState


def run(query: str):
    """Run the research graph for a single question."""
    if not query or not query.strip():
        raise ValueError("A non-empty research question is required.")

    graph = build_graph()
    initial_state = ResearchState(query=query.strip())
    return graph.invoke(initial_state)


def _to_mapping(result):
    if is_dataclass(result):
        return asdict(result)
    if isinstance(result, dict):
        return result
    return {"result": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the autonomous AI research agent.")
    parser.add_argument("query", nargs="*", help="Research question")
    args = parser.parse_args()

    query = " ".join(args.query).strip()
    if not query:
        query = input("Research question: ").strip()

    result = _to_mapping(run(query))
    print("Sources:", len(result.get("sources", [])))
    print("Confidence:", result.get("confidence", 0.0))
    print("\nSynthesis:\n")
    print(result.get("synthesis", "No synthesis generated."))
