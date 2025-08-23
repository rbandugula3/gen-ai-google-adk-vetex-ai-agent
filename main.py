import vertexai
from vertexai.preview import reasoning_engines
from vertexai import agent_engines
from google.adk.cli.fast_api import get_fast_api_app
from simple_adk_agents.agent import root_agent


PROJECT_ID = "gen-lang-client-0405228890"
LOCATION = "us-central1"
STAGING_BUCKET = "gs://gcp-adk-agents"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
    staging_bucket=STAGING_BUCKET,
)

app = reasoning_engines.AdkApp(
    agent=root_agent,
    enable_tracing=True,
)

print("Starting deployment to Vertex AI Agent Engine...")

remote_app = agent_engines.create(
    agent_engine=app,
    requirements=[
        "google-cloud-aiplatform[adk,agent_engines]"   
    ],
    display_name="simple-vertexai-agent"
)

print("Deployment complete!")
print(f"Once complete, your agent's resource name will be: {remote_app.resource_name}")