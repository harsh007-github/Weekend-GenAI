from SearchAgent import search
from SummarizerAgent import summarize
from FactCheckAgent import confidenceScore
def orchestrate(userQuery: str):
    # Call first agent
    searchSources = dict(search(userQuery))
    # Pass first output into second agent
    summary = summarize(userQuery, searchSources)
    # Compute the confidence score
    return {"summary": summary, "confidence":confidenceScore}
    


    
    