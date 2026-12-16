from .FactCheckAgent import FactCheckAgent
from .models import ResearchState
from .SearchAgent import SearchAgent
from .SummarizerAgent import SummarizerAgent


class ResearchOrchestrator:
    """Coordinates SearchAgent, SummarizerAgent, and FactCheckAgent over ResearchState."""

    def __init__(self) -> None:
        self.search_agent = SearchAgent()
        self.summarizer_agent = SummarizerAgent()
        self.factcheck_agent = FactCheckAgent()

    def orchestrate(self, query: str) -> ResearchState:
        """Execute the research pipeline for `query` and return the completed ResearchState."""
        state = ResearchState(query=query)

        # Step 1: Detailed research
        state.search_output = self.search_agent.search(query)

        # Step 2: Condense into a concise summary
        state.summarizer_output = self.summarizer_agent.summarize(
            state.query,
            state.search_output,
        )

        # Step 3: Fact-check summary against search notes & sources
        state.factcheck_output = self.factcheck_agent.FactCheck(
            state.search_output,
            state.summarizer_output,
        )

        return state