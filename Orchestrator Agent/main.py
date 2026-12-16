from Agents import ResearchOrchestrator


def main() -> None:
    query = "How does Raft consensus handle leader election and log replication?"

    orchestrator = ResearchOrchestrator()
    state = orchestrator.orchestrate(query)

    print(f"Query: {state.query}\n")

    if state.factcheck_output:
        print(f"Confidence Score: {state.factcheck_output.confidence_score}/10")
        print(f"Reasoning: {state.factcheck_output.reasoning}\n")
        print("Final Summary:")
        print(state.factcheck_output.final_summary)
    elif state.summarizer_output:
        print("Summary (unverified):")
        print(state.summarizer_output.summary)
    elif state.search_output:
        print("Detailed Answer (unsummarized):")
        print(state.search_output.detailed_answer)

    sources = state.search_output.sources if state.search_output else []
    print("\nSources:")
    if sources:
        for source in sources:
            print(f"- {source}")
    else:
        print("- None provided")


if __name__ == "__main__":
    main()