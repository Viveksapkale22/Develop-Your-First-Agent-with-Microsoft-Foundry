# Develop Your First Agent with Microsoft Foundry

## Overview

This project demonstrates how to build and interact with your first AI agent using Microsoft Foundry. The notebook walks through the complete process of setting up the environment, authenticating with Azure, creating an AI agent, and testing agent responses.

## Learning Objectives

By completing this notebook, you will learn how to:

* Set up a Microsoft Foundry development environment.
* Authenticate with Azure services.
* Create and configure an AI agent.
* Connect to Microsoft AI Foundry resources.
* Send prompts to the agent.
* Process and display agent responses.
* Understand the basic workflow of agent-based AI applications.

## Prerequisites

Before starting, ensure you have:

* A Microsoft account.
* Access to Microsoft AI Foundry.
* An Azure subscription (Free Tier, Azure for Students, or Paid Subscription).
* Google Colab or Jupyter Notebook.
* Python 3.10 or later.

## Technologies Used

* Python
* Microsoft AI Foundry
* Azure AI Services
* Azure Identity
* Google Colab

## Project Structure

```text
Develop-Your-First-Agent-With-Microsoft-Foundry/
│
├── agent.ipynb
├── README.md
└── requirements.txt
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Develop-Your-First-Agent-With-Microsoft-Foundry
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Authenticate with Azure

For local environments:

```bash
az login
```

If Multi-Factor Authentication (MFA) is enabled:

```bash
az login --use-device-code
```

### 4. Configure Microsoft Foundry

Provide the following information:

* Project Endpoint
* Subscription ID
* Resource Group
* Agent Configuration

## Running the Notebook

Open the notebook in Google Colab or Jupyter:

```bash
jupyter notebook
```

or upload the notebook directly to Google Colab.

Execute each cell in sequence.

## Example Workflow

1. Authenticate with Azure.
2. Connect to Microsoft Foundry.
3. Create an AI agent.
4. Submit a user prompt.
5. Receive and display the response.
6. Experiment with different prompts and configurations.

## Expected Outcome

After completing the notebook, you will have:

* Successfully connected to Microsoft AI Foundry.
* Created your first AI agent.
* Sent prompts and received responses.
* Gained practical experience with agent-based AI development.

## Troubleshooting

### MFA Authentication Error

If you encounter:

```text
AADSTS50076: Multi-Factor Authentication required
```

Use:

```bash
az login --use-device-code
```

and complete authentication through the browser.

### No Subscription Found

Verify your account:

```bash
az account list --output table
```

Ensure the account you use has an active Azure subscription.

## Resources

* Microsoft AI Foundry Documentation
* Azure CLI Documentation
* Azure AI Services Documentation
* Google Colab Documentation

## License

This project is provided for educational and learning purposes.

---

Developed as part of the Microsoft Foundry learning journey.
