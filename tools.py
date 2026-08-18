from langchain_community.tools import WikipediaQueryRun,DuckDuckGoSearchResults
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime

#user defined custom tool calling
def save_to_txt(data=str,filename="output_research.txt"):
    timestamp=datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
    formatted_text=f"--Research Output-- \n Timestamp:{timestamp}\n\n{data}\n\n"

    with open(filename,"a",encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data succesfully saved to {filename}"

save_tool=Tool(
    name="savetxt_to_file",
    func=save_to_txt, 
    description="Saves structured Researchdata to a text file",

)

search=DuckDuckGoSearchResults()
search_tool=Tool(
    name="search",
    func=search.run,
    description="Search the web for information",
)

api_wrapper=WikipediaAPIWrapper(top_k_results=2,doc_content_chars_max=500) # thisn will instruct wikipidia to give top 2 results and max of 500 words
wiki_tool=WikipediaQueryRun(api_wrapper=api_wrapper)
