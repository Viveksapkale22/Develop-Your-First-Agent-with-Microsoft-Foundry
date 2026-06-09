# Before running the sample
# pip install azure-ai-projects>=2.0.0

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

my_endpoint = "https://viveksapkale0022-5004-resource.services.ai.azure.com/api/projects/viveksapkale0022-1711"

project_client = AIProjectClient(
    endpoint=my_endpoint,
    credential=DefaultAzureCredential(),
)

my_agent = "first-deploy"
my_version = "1"

openai_client = project_client.get_openai_client()

# Reference the agent to get a response iteratively
while True:
    user_prompt = input("\nEnter a prompt for the agent (or 'quit' to exit): ").strip()
    
    if user_prompt.lower() == "quit":
        print("Exiting...")
        break
    
    if not user_prompt:
        print("Please enter a valid prompt.")
        continue
    
    response = openai_client.responses.create(
        input=[{"role": "user", "content": user_prompt}],
        extra_body={"agent_reference": {"name": my_agent, "version": my_version, "type": "agent_reference"}},
    )
    
    print(f"Response output: {response.output_text}")