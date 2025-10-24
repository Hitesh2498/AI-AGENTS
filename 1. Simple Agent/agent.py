from agno.agent import Agent
from agno.tools.calculator import CalculatorTools
from agno.tools.wikipedia import WikipediaTools
from agno.models.groq import Groq

agent = Agent(
    name="Agent",
    instructions="always use tools to answer questions",
    model=Groq(
        id="openai/gpt-oss-120b",
        api_key="Add your own Groq API key here"
    ),
    tools=[CalculatorTools(), WikipediaTools()],
    debug_mode=True
)

def main():
    print("🧮 Calculator Agent (type 'quit' or 'exit' to stop)\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit"]:
            print("👋 Goodbye!")
            break
        try:
            response = agent.run(user_input)
            print(f"🤖 {response.content}\n")
        except Exception as e:
            print(f"⚠️ Error: {e}\n")
if __name__ == "__main__":
    main()