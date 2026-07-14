import pathlib
from google.adk.agents import LlmAgent

def build_root() -> LlmAgent:
    prompt_path = pathlib.Path(__file__).parent / "prompts" / "orchestrator.md"
    system_prompt = prompt_path.read_text()
    
    return LlmAgent(
        name="launchpad",
        model="gemini-2.5-flash",
        instruction=system_prompt,
        tools=[],
    )

root_agent = build_root()
app = root_agent
