from google.adk.agents import LlmAgent

root_agent= LlmAgent(
    name="simple_adk_agent",
    model="gemini-2.0-flash", 
    description="Friendly Greeting Agent",
    instruction=(
        "You are a friendly agent that greets users. "
        "Your goal is to first ask for the user's name and then, "
        "once they provide it, respond with a friendly greeting message using their name."
    ),
)