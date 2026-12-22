from langgraph.graph import StateGraph, START,END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

from state import BlogState
from agents import get_llm,researcher_agent,writer_agent,editor_agent


MAX_REVISION=3


 ### nodes - edges( defining the nodes)

def researcher_node(state:BlogState):
    """ Researcher Agent generates (or revises) the research outline"""

    llm=get_llm()
    research_data=researcher_agent(
        llm=llm,
        topic=state.topic,
        audinece=state.audience,
        feedback=state.research_feedback
    )
    state.research=research_data
    state.research_feedback=""
    return state


def human_review_research_node(state:BlogState):
    """ Pause and ask the human to approve the research or send the feedback """
    decission=interrupt({
        "stage":"researcher_review",
        "research":state.research,
        "instructions":(
            "Reply with 'approve' to continue to writing ",
            "or describe what to change  to send  it back  to the researcher."
        )
    })
    

             
