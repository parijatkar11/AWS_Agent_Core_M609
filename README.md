# Bedrock AgentCore without container management

This project runs a Python [Strands](https://strandsagents.com/) agent on
Amazon Bedrock AgentCore Runtime using **direct code deployment (CodeZip)**.
The AgentCore CLI packages the code and dependencies; Docker and container
management are not required. The sample answers prompts using a Bedrock model
and includes an `add_numbers` tool. Each invocation starts a fresh conversation.

## Prerequisites

- Node.js 20.12 or later, Python 3.10 or later, and
  [uv](https://docs.astral.sh/uv/getting-started/installation/).
- The [AgentCore CLI](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-cli-get-started.html):
  `npm install -g @aws/agentcore`.
- AWS credentials and a default Region configured for the AWS CLI. Choose a
  Region supporting AgentCore direct code deployment and the model. The caller
  needs permission to deploy AgentCore, CloudFormation, IAM, S3 and CDK
  bootstrap resources; deployment and model inference incur AWS charges.
- Access to the Bedrock model in `app/agent/main.py`. Change `MODEL_ID` to a
  model or inference profile available to your account and Region if needed.
  The deployed runtime role receives model invocation permissions from the
  AgentCore CDK construct; local development uses your AWS credentials.

## Run locally

From the repository root, install the generated CDK and Python dependencies:

```bash
agentcore config disableDependencyManagement true
cd agentcore/cdk && npm ci && cd ../..
cd app/agent && uv sync && cd ../..
agentcore dev --no-browser
```

The CLI setting is global: it prevents the CLI from replacing the CDK versions
pinned in this project with its older bundled versions. It also affects other
AgentCore projects; restore CLI-managed versions with
`agentcore config disableDependencyManagement false` when appropriate.

In another terminal:

```bash
curl -X POST http://localhost:8080/invocations \
  -H 'Content-Type: application/json' \
  -d '{"prompt":"What is 23 plus 19?"}'
```

## Deploy and invoke

From the repository root:

```bash
agentcore build
agentcore deploy
agentcore invoke --runtime agent --payload '{"prompt":"What is 23 plus 19?"}'
```

The CLI creates a default deployment target from the configured account and
Region and bootstraps CDK if needed. It deploys `app/agent` as a CodeZip
runtime; `agentcore/agentcore.json` declares the runtime. See
[direct code deployment](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-get-started-code-deploy-python.html)
for supported Regions, runtime requirements, and limits.
