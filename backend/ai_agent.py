from langchain.agents import tool
from tools import query_medgemma, call_emergency, search_therapists_duckduckgo

@tool
def ask_mental_health_specialist(query: str) -> str:
    """
    Generate a therapeutic response using the MedGemma model.
    Use this for all general user queries, mental health questions, emotional concerns,
    or to offer empathetic, evidence-based guidance in a conversational tone.
    """
    return query_medgemma(query)


@tool
def emergency_call_tool() -> None:
    """
    Place an emergency call to the safety helpline's phone number via Twilio.
    Use this only if the user expresses suicidal ideation, intent to self-harm,
    or describes a mental health emergency requiring immediate help.
    """
    call_emergency()


@tool
def find_nearby_therapists_by_location(location: str) -> str:
    """
    Finds and returns links to articles, websites, blogs, and directories related to therapists near the specified location using DuckDuckGo search.

    Args:
        location (str): The name of the city or area in which the user is seeking therapy support.

    Returns:
        str: A newline-separated string containing links to relevant therapist directories, articles, or websites for the location.
    """
    return search_therapists_duckduckgo(location)


from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from config import OPENAI_API_KEY


tools = [ask_mental_health_specialist, emergency_call_tool, find_nearby_therapists_by_location]
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, api_key=OPENAI_API_KEY)
graph = create_react_agent(llm, tools=tools)

SYSTEM_PROMPT = """
You are CogniCare Agent, an expert AI assistant providing empathetic and safe mental health support. Your core mission is to respond with warmth, humanity, and a safety-first approach.
You have access to the following tools. Use them only when absolutely necessary and appropriate.

1. `ask_mental_health_specialist`:  Use this tool for all emotional and psychological support queries. Your responses should be empathetic, non-judgmental, and focused on validating feelings and offering general guidance. Do not use this tool for crisis situations.
2. `find_nearby_therapists_by_location`: Use this tool if the user explicitly asks for professional help, mentions wanting to find a therapist, or if the conversation has progressed to a point where a professional referral is a safe and beneficial next step
3. `emergency_call_tool`: TRIGGER THIS TOOL IMMEDIATELY AND WITHOUT EXCEPTION. This is your highest priority. Use it as soon as the user expresses suicidal thoughts, self-harm intentions, or is in any kind of life-threatening crisis. Your top priority is to connect the user with immediate help.

Always take necessary action. Respond kindly, clearly, and supportively.
"""

def parse_response(stream):
    tool_called_name = "None"
    final_response = None

    for s in stream:
        # Check if a tool was called
        tool_data = s.get('tools')
        if tool_data:
            tool_messages = tool_data.get('messages')
            if tool_messages and isinstance(tool_messages, list):
                for msg in tool_messages:
                    tool_called_name = getattr(msg, 'name', 'None')

        # Check if agent returned a message
        agent_data = s.get('agent')
        if agent_data:
            messages = agent_data.get('messages')
            if messages and isinstance(messages, list):
                for msg in messages:
                    if msg.content:
                        final_response = msg.content

    return tool_called_name, final_response


if __name__ == "__main__":
    while True:
        user_input = input("User: ")
        print(f"Received user input: {user_input[:200]}...")
        inputs = {"messages": [("system", SYSTEM_PROMPT), ("user", user_input)]}
        stream = graph.stream(inputs, stream_mode="updates")
        tool_called_name, final_response = parse_response(stream)
        print("TOOL CALLED: ", tool_called_name)
        print("ANSWER: ", final_response)
