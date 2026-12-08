from dotenv import load_dotenv
import asyncio
load_dotenv()
from langchain_anthropic import ChatAnthropic
from pydantic import BaseModel, Field
from typing import Optional,List, Annotated
from operator import add
from langgraph.graph import StateGraph, START,END
from langchain.messages import HumanMessage

llm = ChatAnthropic(model="claude-haiku-4-5", max_tokens=1000)

print(llm.invoke("What is the capital of France?"))


class InputModel(BaseModel):

    messages : Annotated[List,add] = Field(..., description="A list of messages to be processed")
    final_answer : Optional[str] = Field(None, description="The final answer after processing the messages")


async def llm_enrich(state:InputModel) -> InputModel:

    messages = state.messages[-1].content

    prompt = f"""Please remove any grammatical errors and re-write the following text in more professional tone.\n\n{messages}"""
    response = await llm.ainvoke(prompt)
    return {"messages": [response]}

async def llm_execute(state:InputModel) -> InputModel:
    enriched_message = state.messages[-1].content
    prompt = f"""Answer to this question {enriched_message}"""
    response = await llm.ainvoke(prompt)
    return {"messages": [response]}


async def llm_summarize(state:InputModel) -> InputModel:
    enriched_chat = "\n".join([msg.content for msg in state.messages])
    prompt  = f"""Please summarize the following chat in a concise manner:\n\n{enriched_chat}"""
    response = await llm.ainvoke(prompt)
    return {"messages": [response], "final_answer": response.content}



llm_graph = StateGraph(InputModel)
llm_graph.add_node("llm_enrich",llm_enrich)
llm_graph.add_node("llm_execute",llm_execute)
llm_graph.add_node("llm_summarize",llm_summarize)


llm_graph.add_edge(START,"llm_enrich")
llm_graph.add_edge("llm_enrich","llm_execute")
llm_graph.add_edge("llm_execute","llm_summarize")
llm_graph.add_edge("llm_summarize",END)
compiled_graph = llm_graph.compile()




# # Generate the image
# png = compiled_graph.get_graph().draw_mermaid_png()
# with open("llm_graph.png", "wb") as f:
#     f.write(png)

async def run_graph():
    response = await compiled_graph.ainvoke(
        {
            "messages":[HumanMessage(content="What are agentic AL I wnt too know")],
            "final_answer":None
        }
    )
    print(response['final_answer'])

asyncio.run(run_graph())

# response = compiled_graph.ainvoke(
#     {


#         "messages":[HumanMessage(content="What are agentic AL I wnt too know")],
#         "final_answer":None
#     }
# )

# print(response)