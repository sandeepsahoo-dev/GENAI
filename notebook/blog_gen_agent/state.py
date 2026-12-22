from pydantic import BaseModel


class BlogState(BaseModel):
    ##User Input
    topic:str=""
    audience:str="general reader"


     ## researcher output
    research:str=""
    research_feedback:str=""


    ##  Writer output
    draft:str=""
    draft_feedback:str=""

    ##metadata
    revision_count:int=0
    