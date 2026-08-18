from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate  #for prompt template
from langchain_core.output_parsers import PydanticOutputParser # this is for the generating using some schema or model  
from langchain_classic.agents import create_tool_calling_agent,AgentExecutor
from tools import search_tool,wiki_tool,save_tool
 
load_dotenv()
class ResearchResponse(BaseModel): #instructing the llm model to have specific output format
    topic:str
    summary:str
    sources:list[str]
    tools_used:list[str]

llm=ChatGoogleGenerativeAI(model="gemini-3.7-flash")
# response=llm.invoke("What is Sanskrit?")
# print(response.content)
parser=PydanticOutputParser(pydantic_object=ResearchResponse)
prompts=ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder","{chat_history}"),
        ("human","{query}"),
        ("placeholder","{agent_scratchpad}")
    ]
).partial(format_instructions=parser.get_format_instructions())

tools=[search_tool,wiki_tool,save_tool ]
agent=create_tool_calling_agent(
    llm=llm,
    prompt=prompts,
    tools=tools
)

agent_executor=AgentExecutor(agent=agent,tools=tools,verbose=True)
query=input("What can I help in your Re-search?")
agent_invoke=agent_executor.invoke({"query":query})


try:
    structure_response=parser.parse(agent_invoke.get("output")[0]["text"])
    print(structure_response)
except Exception as e:
    print("Error has occcurerd during parsing ",e,"Raw-Response",agent_invoke)

