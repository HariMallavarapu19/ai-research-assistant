
from typing import Annotated,TypedDict
from langgraph.graph import StateGraph,START,END
import operator

class ResearchState(TypedDict):
    task:str
    results:Annotated[list[str],operator.add]
    messages:Annotated[list[str],operator.add]

def research_langgraph(state:ResearchState):
    print("Researchingn Langgraph......")
    return {
        "results":["Langraph is a framework used for graph based workflow"],
        "messages":["Research completed"]
    }

def research_crewai(state:ResearchState):
    print("Researching crewai......")
    return {
        "results":["Crew ai is a role based agent collaboration"],
        "messages":["Research crewai completed."]
    }

def research_autogen(state:ResearchState):
    print("Reseaching autogen.......")
    return {
        "results":["Autogen is a multi agent conversation framework."],
        "messages":["Autogen Research Completed"]
    }

def aggregator(state:ResearchState):
    return {
        "messages":["All research results collected"]
    }


builder=StateGraph(ResearchState)

builder.add_node("langgraph",research_langgraph)
builder.add_node("crewai",research_crewai)
builder.add_node("autogen",research_autogen)
builder.add_node("aggregator",aggregator)

builder.add_edge(START,"langgraph")
builder.add_edge(START,"crewai")
builder.add_edge(START,"autogen")

builder.add_edge("aggregator",END)

graph=builder.compile()

if __name__=="__main__":

    initiale_state={
        "task":"Research AI agent framework",
        "results":[],
        "messages":[]
    }

    final_state=graph.invoke(initiale_state)

    print("\n---Final Results---")
    for result in final_state['results']:
        print(result)
