import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


### GET LLM
def get_llm(model="openrouter/free",temperature:float=0.2):
    api_key=os.getenv("OPENROUTER_API_KEY")
    base_url="https://openrouter.ai/api/v1"
    llm=ChatOpenAI(model=model,temperature=temperature,api_key=api_key,base_url=base_url)
    return llm





### Researcher Agent
researcher_prompt=ChatPromptTemplate.from_messages([
    {"role":"system","content":"""
    "You are a research agent. given a blog topic and audience, produce a clear."
    "structured research outline. Include:\n"
    "1. 5-7 key points the blog should cover \n"
    "2. Important facts, stats, or examples for each point\n"
    "3. Suggested angle  or hook \n"
    "be concise. Use bullet points. Do not  write the full blog yet."
"""},
{"role":"user", "content":"Topic:{topic},Audience:{audience},{revision_hints},write the research outline now"}
])


def researcher_agent(llm:ChatOpenAI,topic:str,audience:str,feedback:str="")->str:
    revision_hints=f"The human provided this feedback on your previous  research - please address it : {feedback}."
    if not feedback:
        revision_hints="this is your first attempt."
    chain=researcher_prompt|llm
    result=chain.invoke({
        "topic":topic,
        "audience":audience,
        "revision_hints":revision_hints
    })
    return result.content

### writer agent

writer_prompt=ChatPromptTemplate.from_messages([
    {"role":"system","content":"""
    "You are a Blog agent. Using the research notes provided, write a complete,"
    "engaging blog post. \n"
    "Rules:\n"
    "Length: 500-800 words \n"
    "Stracture: cathy title, intro hook, 3-5 sections with H2 heading, conclusion \n"
    "Tone : clear ,friendly, suited to the target audience \n"
    "Use markdown formatting \n"
    " do not add a 'word count' line at the end "
"""},
{"role":"user", "content":"""
Topic : {topic},
Audience:{audience},
Research Notes;{research}

{revision_hints}

write the full blog post now
"""}
])


def writer_agent(llm:ChatOpenAI,topic:str,audience:str,research:str="",feedback:str="")->str:
    revision_hints=f"The human provided this feedback on your previous  draft and asked for these changes   : {feedback}.Please apply these changes during writing the blog ."
    if not feedback:
        revision_hints="this is your first attempt."
    chain=writer_prompt | llm
    result=chain.invoke({
        "topic":topic,
        "audience":audience,
        "research":research,
        "revision_hints":revision_hints

    })
    return result.content


### Editor Prompt

editor_prompt=ChatPromptTemplate.from_messages([
    {"role":"system","content":"""
    "You are a Editor agent. the final quality gate before publishing,"
    "take the draft and produce the final polished version , specifically"
    "fix grammar , spelling and awkward phrasing. \n"
    "Tighten wordy sentences:\n"
    "Imporve flow and transitions between sections\n"
    "make the title and intro more compelling if needed \n"
    "keep the same stracture and markdown formatting\n"
    "blog wording should look like human, not a AI, and dont use any sepcial  chars and comples/ fancy words.\n"
    " do not add a 'Output only the final polished blog post -- no commentary "
"""},
{"role":"user", "content":"""
Topic : {topic},
draft:{draft}

Return the published blog post.
"""}
])



def editor_agent(llm:ChatOpenAI,topic:str,draft:str="")->str:
    
    chain=editor_prompt | llm
    result=chain.invoke({
        "topic":topic,
       "draft": draft

    })
    return result.content