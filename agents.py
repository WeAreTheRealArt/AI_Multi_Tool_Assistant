from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import (get_weather,github_search)

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

llm_with_tools = llm.bind_tools([get_weather,github_search])


def run_agent(query):

    try:

        response = llm_with_tools.invoke(query)
        

        # No tool needed
        if not response.tool_calls:
            return llm.invoke(query).content

        # Execute tool
        tool_call = response.tool_calls[0]

        tool_name = tool_call["name"]

        if tool_name == "get_weather":

           city = tool_call["args"]["city"]
 
           result = get_weather.invoke(city)

        elif tool_name == "github_search":
            
            topic = tool_call["args"]["topic"]

            result = github_search.invoke(topic)

        # Send tool result back to Gemini
        final_response = llm.invoke(
            f"""
            User Question:
            {query}

            Tool Result:
            {result}

            Answer the user naturally.
            """
        )

        return final_response.content

    except Exception as e:

       if "RESOURCE_EXHAUSTED" in str(e):

           return (
               "Gemini API quota exceeded. "
               "Please try again later."
            )

    return f"Error: {e}"
       


if __name__ == "__main__":

    query = input("Ask something: ")

    answer = run_agent(query)

    print("\nAssistant:", answer)


