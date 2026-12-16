from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from .llm import get_llm
from .models import FactCheckOutput, SummarizerOutput, SearchOutput


class FactCheckAgent:
    def __init__(self):
        llm = get_llm()
        self.parser = PydanticOutputParser(pydantic_object=FactCheckOutput)
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a careful fact-checking and verification specialist. "
                    "Evaluate the candidate summary against the user's query and any provided "
                    "research notes or sources. Assign a confidence_score between 0.0 and 10.0 "
                    "reflecting factual accuracy, completeness, and alignment with the source material. "
                    "Explain your scoring briefly in reasoning, and return the polished or verified "
                    "summary in final_summary without inventing unsupported facts.\n\n"
                    "{format_instructions}",
                ),
                (
                    "human",
                    "User Query:\n{query}\n\n"
                    "Candidate Summary:\n{summary}\n\n"
                    "Reference Research Notes:\n{reference_context}\n\n"
                    "Sources:\n{sources}",
                ),
            ]
        ).partial(format_instructions=self.parser.get_format_instructions())
        self.chain = prompt | llm | self.parser

    def FactCheck(self, search_output: SearchOutput, summary: SummarizerOutput) -> FactCheckOutput:
        formatted_sources = (
            "\n".join(f"- {source}" for source in search_output.sources) or "None provided"
        )
        return self.chain.invoke(
            {
                "query": search_output.query,
                "summary": summary.summary,
                "reference_context": search_output.detailed_answer,
                "sources": formatted_sources,
            }
        )