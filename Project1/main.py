from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic arithmetic calculations with numbers"""
    print("Tool has been called.")
    return f"The sum of {a} and {b} is {a + b}"

@tool
def say_hello(name: str) -> str:
     """Useful for greeting a user"""
     print("Tool has been called.")
     return f"Hello {name}, I hope you are well today"

def main():
    model = ChatGroq(
       model="llama-3.3-70b-versatile",
        temperature=0
    )

    tools = [calculator, say_hello]

    agent_executor = create_agent(
       model=model,
        tools=tools,
        system_prompt=(
            "You are a helpful assistant. "
            "Use tools ONLY when the user clearly asks to do a calculation or explicitly provides a name or hi , hello like greetings. "
       
            "If the user just chats, respond normally."
        )
    )

    print("\nWelcome! Type 'quit' to exit.")
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == "quit":
            break

        response = agent_executor.invoke({"messages": [HumanMessage(content=user_input)]})
        print("\nAssistant:", response["messages"][-1].content)

if __name__ == "__main__":
    main()
