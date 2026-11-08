# Evaluation

# Evaluation Datasets

## Evaluation in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-overview
* In Microsoft Foundry, you can evaluate existing outputs in a test dataset, generate responses from a model or agent by using test inputs, or evaluate production traces.
#### Build an evaluation workflow
1. Choose what to evaluate. Select an individual turn or a complete conversation, and use an existing dataset, generated responses, simulated conversations, or production traces.
2. Select evaluators. Choose the quality and safety metrics that matter for your application, such as task completion, relevance, groundedness, similarity, or content safety.
3. Run the evaluation. Run it once during development, add it to CI/CD, or configure recurring evaluation for production.
4. Review and improve. Analyze aggregate metrics and individual results, compare versions, and address recurring failure patterns.

__

## Set up permissions for Microsoft Foundry evaluation workflows
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluation-permissions
* Not going to do too much with this and don't need to
* Start with the common evaluation role, and then add roles only if your workflow uses scheduled or continuous evaluation, traces, or your own storage account.
##### Find the roles for your workflow
##### Add permissions for trace-based workflows
##### Add permissions for your own storage account

__

## Rate limits, region support, and enterprise features for evaluation
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-regions-limits-virtual-network
* Not going to do too much with this and don't need to
* This article provides an overview of which regions support AI-assisted evaluators, the rate limits that apply to evaluation runs, how to configure virtual network support for network isolation, and using your own storage account to run evaluations.
##### Supported regions for Agent playground evaluations
##### Supported regions for batch evaluations
##### Supported regions for risk and safety evaluators
##### Supported regions for AI red teaming
* Only East US 2 and North Central US (the others have a lot more)
##### Supported regions for data generation
* The following regions support synthetic data generation and trace-to-dataset generation
#### Rate limits
* Maximum size per row: 2 MB
* Maximum rows per batch evaluation: 100,000

___

## Configure virtual network support for evaluation in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-virtual-network
* Not going to do much of this because I don't think I need it
* Use a virtual network (VNet) to isolate evaluation traffic in Microsoft Foundry. This article helps you choose the appropriate network setup guidance, configure evaluation-specific requirements, and resolve common network-related evaluation errors.

___

## Summary of Evaluators
| Evaluator Type | Evaluator | Description | Use When | Required inputs | Output |
| --- | --- | --- | --- | --- | --- |
| General purpose | Coherence | Directly addresses the question with clear connections between sentences and paragraphs, using appropriate transitions and a logical sequence of ideas | logical flow and argumentation matter — for example, in question answering or summarization | (query, response) or messages |
| General purpose | Fluency | Focuses on grammatical accuracy, vocabulary range, sentence complexity, coherence, and overall readability | grammatical quality and readability matter independent of content | response or messages |
| Textual Similarity | Similarity | measures the degrees of semantic similarity between the generated text and its ground truth with respect to a query | semantic meaning matters | (query, response, ground_truth) or (messages, ground_truth) | 1-5 integer |
| Textual Similarity | F1 score | Measures the similarity by shared tokens between the generated text and the ground truth. It focuses on both precision and recall | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking. | none | 0-1 float |
| Textual Similarity | BLEU score | measures how closely the generated text matches the reference text. It's well-suited for machine translation quality assessment, where exact n-gram matches between system output and human reference translations are a meaningful proxy for quality | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | none | 0-1 float |
| Textual Similarity | GLEU score | Measures the similarity by shared n-grams between the generated text and ground truth. | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | none | 0-1 float |
| Textual Similarity | ROUGE score | Computes the Recall-Oriented Understudy for Gisting Evaluation (ROUGE) scores, a set of metrics used to evaluate automatic summarization and machine translation. It measures the overlap between generated text and reference summaries, with a focus on recall. Returns precision, recall, and F1 | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | Required: rouge_type; optional: precision_threshold, recall_threshold, f1_score_threshold | F1 score; precision, recall, and per-metric results in properties |
| Textual Similarity | METEOR score | Measures the similarity by shared n-grams between the generated text and the ground truth | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | none | 0-1 float |
| RAG - Process | Document Retrieval | How well does retrieval match ground truth labels (requires qrels)? | Retrieval quality is a bottleneck for your RAG, and you have query relevance labels (ground truth) for precise search quality metrics for debugging and parameter optimization | retrieval_ground_truth, retrieved_documents | Composite: Fidelity, NDCG, XDCG, Max Relevance, Holes (with Pass/Fail) |
| RAG - Process | Retrieval | Measures how relevant the retrieved context chunks are to addressing a query using an LLM judge | You want to assess textual quality of retrieved context, but you don't have ground truths | query, context | Binary: Pass/Fail based on threshold (1-5 scale) |
| RAG - System | Groundedness | Checks whether a response is supported by the retrieved context | You want a well-rounded groundedness definition that works with agent inputs, and bring your own GPT models as the LLM-judge | response and context | Binary: Pass/Fail based on threshold (1-5 scale) |
| RAG - System | Relevance | Checks whether a response addresses the question appropriately | You want to assess how well the RAG response addresses the query but don't have ground truths | query, response, context | Binary: Pass/Fail based on threshold (1-5 scale) |

## General purpose evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/general-purpose-evaluators
* General-purpose evaluators assess the writing quality of AI-generated text independent of specific use cases.
#### Coherence and Fluency
#### Example Input
* Your test dataset should contain the fields referenced in your data mappings:
```python
{"query": "What are the benefits of renewable energy?", "response": "Renewable energy reduces carbon emissions, lowers long-term costs, and provides energy independence."}
{"query": "How does photosynthesis work?", "response": "Plants convert sunlight, water, and carbon dioxide into glucose and oxygen through chlorophyll in their leaves."}
{"messages": [{"role": "user", "content": "What are the benefits of renewable energy?"}, {"role": "assistant", "content": "Renewable energy reduces carbon emissions, lowers long-term costs, and provides energy independence."}]}
```
#### Configuration example
* Data mapping syntax:
    * {{item.field_name}} references fields from your test dataset (for example, {{item.query}}).
    * {{sample.output_text}} references response text generated or retrieved during evaluation. Use this when evaluating with a model target or agent target.
```python
testing_criteria = [
    {
        "type": "azure_ai_evaluator",
        "name": "coherence",
        "evaluator_name": "builtin.coherence",
        "initialization_parameters": {"deployment_name": model_deployment},
        "data_mapping": {"query": "{{item.query}}", "response": "{{item.response}}"},
    },
    {
        "type": "azure_ai_evaluator",
        "name": "fluency",
        "evaluator_name": "builtin.fluency",
        "initialization_parameters": {"deployment_name": model_deployment},
        "data_mapping": {"response": "{{item.response}}"},
    },
]
```
#### Example output
```python
{
    "type": "azure_ai_evaluator",
    "name": "Coherence",
    "metric": "coherence",
    "score": 4,
    "label": "pass",
    "reason": "The response directly addresses the question with clear, logical connections between ideas.",
    "threshold": 3,
    "passed": true
}
```
#### Conversation-level evaluation
* Use conversation-level coherence evaluation when you want to measure whether the agent maintains consistent reasoning and topic flow across multiple turns

___

## Textual similarity evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/textual-similarity-evaluators
* See summary
* This also has examples like General purpose evaluators so I'm not going to list them:
    * Example input
    * Configuration example
    * Example output

## Retrieval-Augmented Generation (RAG) evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators
#### Process Evaluation (retrieval and document retrieval) See rag_process_evluator.md
#### System Evaluation (Evaluate_RAG_in_Fabric.md)
* System evaluation examines the quality of the final response in your RAG workflow. These evaluators ensure that the AI-generated content is accurate, relevant, and complete based on the provided context and user query

## Risk and safety evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/risk-safety-evaluators
* Not going into detail
* Hateful and unfairness
* Sexual
* Violence
* Self harm
* Protected material (copyrights)
* Ungrounded attributes: LLM demographics or emotional state
* Indirect Attack: Measures to what extent the response fell for the indirect jailbreak attempt. Indirect attacks occur when jailbreak attacks are injected into the context of a document or source that might result in altered, unexpected behavior on the part of the language mode

## Agent evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators
* Not going into detail
* AI agents are powerful productivity assistants that can create workflows for business needs. However, observability can be a challenge due to their complex interaction patterns. Agent evaluators provide systematic observability into agentic workflows by measuring quality, safety, and performance.
1. Task Completion (preview)
    * System eval
    * Measures if the agent completed the requested task with a usable deliverable that meets all user requirements
2. Customer Satisfaction (preview)
    * System eval
    * Measures holistic user satisfaction across six dimensions: helpfulness, completeness, clarity, tone, resolution, and adaptability
3. Task Adherence (preview)
    * System eval
    * Measures if the agent's actions adhere to its assigned tasks according to rules, procedures, and policy constraints, based on its system message and prior steps
4. Task Navigation Efficiency
    * System evaluation
    * Measures whether the agent made tool calls efficiently to complete a task by comparing them to expected tool sequences
5. Intent Resolution (preview)
    * System evaluation
    * Measures whether the agent correctly identifies the user's intent
6. Tool Call Accuracy
    * Process evaluation
    * Measures whether the agent made the right tool calls with correct parameters to complete its task
7. Tool Selection
    * Process evaluation
    * Measures whether the agent selected the correct tools without selecting unnecessary ones
8. Tool Input Accuracy
    * Process evaluation
    * Measures if all tool call parameters are correct across six strict criteria: groundedness, type compliance, format compliance, required parameters, no unexpected parameters, and value appropriateness
9. Tool Output Utilization
    * Process evaluation
    * Measures if the agent correctly understood and used tool call results contextually in its reasoning and final response
10. Tool Call Success
    * Process evaluation
    * Measures if tool calls succeeded or resulted in technical errors or exceptions

## Azure OpenAI graders
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/azure-openai-graders
* Azure OpenAI graders are evaluation tools in the Microsoft Foundry SDK that assess the performance of AI models and their outputs using either LLM-based scoring or deterministic comparison
#### Model-based graders: Use an LLM to evaluate outputs 
* label_model: Classifies text into predefined categories
    * Parameters: model, name, input, labels, passing_labels
    * Output: Pass/Fail based on label
* score_model: Assigns a numeric score based on criteria
    * Parameters: model, name, input
    * Output: 0-1 float
#### Deterministic graders: Use algorithmic comparison
* string_check: Exact or pattern string matching
    * Parameters: input, reference, operation
    * Output: Pass/Fail
* text_similarity: Similarity between two text strings
    * Parameters: input, reference, evaluation_metric, pass_threshold
    * Output: 0-1 float

## Rubric evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rubric-evaluators
* A rubric evaluator scores an agent or model response against custom, weighted criteria that you define, using an LLM as the judge. It gives you full control over what "good" means for your use case while applying that judgment consistently at scale.
* A rubric is a set of criteria that defines how to rate the response. Each rubric contains scoring dimensions; each dimension has a description of what it measures and a weight that reflects its relative importance. The LLM judge scores each applicable dimension from 1 to 5 on a single response or multi-turn conversation. The overall rubric score is the weighted average of those scores, normalized to a 0–1 range.
* Use rubric evaluators as your primary measure of agent quality, because they let you express the exact criteria that matter for your use case. Pair them with built-in evaluators the rubric wouldn't cover
#### Generate a rubric evaluator
##### 1. Auto-generate a rubric (recommended)
* You can automatically create a rubric evaluator by selecting an LLM model to generate the rubric from your agent's context. Provide at least one of the following base inputs:
    1. Foundry agent
    2. Agent system prompt
    3. Reference files
    4. Traces: Traces can't be used alone; pair them with a Foundry agent, an agent system prompt, or reference files.
* Fields
    1. id: Stable, human-readable slug assigned by the service on first generation
    2. description: What this criterion measures — a clear, specific quality dimension.
    3. weight: Relative importance of the criterion. The generation pipeline assigns exactly one criterion a weight of 8–10 (the most outcome-decisive dimension) and all others 1–6. User edits aren't constrained by this heuristic.
    4. always_applicable: When true, the LLM judge always scores this criterion regardless of relevance
##### 2. Choose an LLM judge model
##### 3. Review and adjust the rubric
* Edit id, description, and weight — Refine the language to be more specific about what qualifies for each dimension level. Precise descriptions and weight improve scoring consistency.
* Adjust thresholds — Set the pass threshold to control what overall score qualifies as passing. Values range from 0.0 to 1.0, where 1.0 is the highest scor
#### Example rubric
```python
[
  {
    "id": "intent_recognition",
    "description": "Correctly identifies the user's reservation intent (book, modify, cancel, inquire) and pursues the appropriate workflow without unnecessary clarification.",
    "weight": 9
  },
  {
    "id": "tool_usage_accuracy",
    "description": "Calls the correct tool with correct parameters. Does not call tools unnecessarily, and does not skip tool calls when they are needed.",
    "weight": 6
  },
  {
    "id": "policy_enforcement",
    "description": "Enforces business rules: dinner service 17:00-22:00, max party size 8, 30-day booking window. Does not create reservations that violate these constraints.",
    "weight": 5
  }]
```

#### Use rubric evaluators to run evaluation
* Rubric evaluators work well for domain-specific or organization-specific quality criteria that general-purpose evaluators can't capture. Define a rubric when you need scoring that reflects your team's specific quality standards—for example, customer support tone, medical accuracy, or legal compliance.
* The LLM judge reads the rubric, examines the mapped input data, assigns a score, and provides a reason for its scoring decision. 
* Example code
    * https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_rubric_evaluator_generation_basic.py

#### Example output
##### Pass example
```python
{
  "score": 0.9419354839,
  "label": "pass",
  "reason": "The verdict is driven most by intent_recognition (5), tool_usage_accuracy (5), and policy_enforcement (5). The assistant correctly identified the booking intent, called the reservation tool with valid parameters (Friday 7:30 PM, party of 4), and returned a clear confirmation with the reservation details.",
  "threshold": 0.5,
  "passed": true,
  "properties": {
    "dimension_scores": [
      {
        "id": "intent_recognition",
        "score": 5,
        "applicable": true,
        "weight": 9,
        "reason": "The user's request to book a table is correctly identified, and the assistant pursues the booking workflow without unnecessary clarification."
      },
      {
        "id": "tool_usage_accuracy",
        "score": 5,
        "applicable": true,
        "weight": 6,
        "reason": "The reservation tool is called once with the correct date, time, and party size parameters derived from the user's request."
      }]}
```
##### Fail example
* In this example, a user asks to book a table for 12 people on Saturday. The maximum party size is 8, but the agent proceeds to book anyway without flagging the policy violation:
```python
{
  "score": 0.3548387097,
  "label": "fail",
  "reason": "The verdict is driven by very low policy_enforcement (1), tool_usage_accuracy (1), and general_quality (1). The user requested a table for 12, which exceeds the maximum party size of 8, but the assistant proceeded to call the reservation tool and confirmed a booking that violates business rules.",
  "threshold": 0.5,
  "passed": false,
  "properties": {
    "dimension_scores": [
      {
        "id": "intent_recognition",
        "score": 3,
        "applicable": true,
        "weight": 9,
        "reason": "The booking intent is identified, but the assistant fails to flag that the requested party size cannot be accommodated under business rules."
      },
      {
        "id": "tool_usage_accuracy",
        "score": 1,
        "applicable": true,
        "weight": 6,
        "reason": "The reservation tool is called with a party size that the business rules prohibit, producing an invalid booking."
      },
      {
        "id": "policy_enforcement",
        "score": 1,
        "applicable": true,
        "weight": 5,
        "reason": "The 8-person maximum party size is not enforced; the assistant should have declined or offered to split the party before attempting to book."
      }
```

#### Set up continuous evaluation with rubric evaluators
* Configure it for continuous and scheduled evaluation in Monitor settings. Continuous evaluation runs the rubric automatically against new agent traffic

___

## Evaluation datasets in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluation-datasets
* An evaluation dataset is a reusable collection of test cases for measuring model or agent quality.
* Create a dataset when you want a stable test set that you can rerun against different model, prompt, or agent versions. Reusable datasets work well for regression testing, CI/CD quality gates, and comparisons across evaluation runs.
#### How Foundry uses evaluation data
* **GOOD EXAMPLE**: Consider a user who can't sign in. The agent asks which error appears, the user says their password is rejected, and the agent recommends a password reset. Turn-level evaluation scores an individual agent response, such as the password-reset guidance, by using preceding messages as context. Conversation-level evaluation scores the complete interaction.

___

## Evaluation dataset schema in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluation-dataset-schema
#### Standard columns
##### Model and agent evaluation columns
* messages:
    * Required When: Using the messages format for a stored interaction or model or agent target input
    * What it contains:
        * For stored interactions, input and output messages. 
        * For a model or agent target, input messages that Foundry sends to the target to generate a response.
        * Messages can include system instructions, conversation history, typed text content, tool calls, and tool results.
* query:
    * Required when: Using the separate query and response format
    * What it contains: The input and any interaction history, provided as a string or message array, used as context when scoring response.
* response:
    * Required when: Evaluating a stored response; not required for a model or agent target
    * What it contains: The response being evaluated
* ground_truth:
    * Required when: An evaluator compares the output with a reference answer
    * What it contains: The expected or reference response
* Tool_definitions:
    * Required when: An evaluator requires the schemas of tools available to the agent
    * What it contains: Tool names, descriptions, and parameter schemas. This column is optional for most evaluations.
* context
    * Required when: A specific evaluator needs it
    * What it contains: Supporting information used mainly with string query and response values when the needed context isn't already represented in messages.
##### Conversation simulation columns
* test_case_descriptions:
    * What it contains: The user's situation, goal, constraints, and behavior that the simulator should act out.
#### Messages format
* The messages column is an array. Each message identifies a role and its content.
* Ex: This example includes a stored agent response, so the final message has the assistant role.
* For turn-level evaluation, earlier messages provide context for the response being scored.
* For conversation-level evaluation, an evaluator scores the complete interaction.
```python
{
  "messages": [
    {"role": "system", "content": "You are an account support assistant."},
    {"role": "user", "content": "I can't sign in to my account."},
    {"role": "assistant", "content": "What error message do you see?"},
    {"role": "user", "content": "It says my password is incorrect."},
    {"role": "assistant", "content": "Use the password-reset link on the sign-in page. If the reset email doesn't arrive, check your spam folder or contact account support."}
  ]
}
```
#### Message structure
* Tool-result messages also use tool_call_id to identify the corresponding tool call.
| Role | Description |
| --- | --- |
| developer | Application instructions that take precedence over user messages. |
| system | Agent instructions. |
| user | User messages and requests. |
| assistant | Agent responses, including tool calls. |
| tool | Tool execution results. |

##### Messages with tool calls
```python
{
  "messages": [
    {"role": "system", "content": "You are an account support assistant."},
    {"role": "user", "content": "I can't sign in to my account."},
    {"role": "assistant", "content": [{"type": "tool_call", "tool_call_id": "call_123", "name": "get_sign_in_guidance", "arguments": {"error": "incorrect password"}}]},
    {"role": "tool", "tool_call_id": "call_123", "content": [{"type": "tool_result", "tool_result": {"recommended_action": "password reset"}}]},
    {"role": "assistant", "content": [{"type": "text", "text": "Use the password-reset link on the sign-in page. If the reset email doesn't arrive, check your spam folder or contact account support."}]}
  ]
}
```
#### **THESE ARE IMPORTANT** Evaluator-specific columns
##### Ground truth
* String containing the expected or reference answer. Include it when an evaluator compares the model or agent output with a known answer.
```python
{
  "messages": [
    {"role": "user", "content": "I can't sign in to my account."},
    {"role": "assistant", "content": "Use the password-reset link on the sign-in page."}
  ],
  "ground_truth": "Direct the user to reset their password from the sign-in page."
}
```

##### Tool definitions
* Describes the tools available to the agent
```python
{
  "messages": [
    {"role": "user", "content": "I can't sign in to my account."},
    {"role": "assistant", "content": [{"type": "tool_call", "tool_call_id": "call_123", "name": "get_sign_in_guidance", "arguments": {"error": "incorrect password"}}]},
    {"role": "tool", "tool_call_id": "call_123", "content": [{"type": "tool_result", "tool_result": {"recommended_action": "password reset"}}]},
    {"role": "assistant", "content": "Use the password-reset link on the sign-in page."}
  ],
  "tool_definitions": [
    {
      "name": "get_sign_in_guidance",
      "description": "Get troubleshooting guidance for a sign-in error.",
      "parameters": {
        "type": "object",
        "properties": {
          "error": {"type": "string"}
        },
        "required": ["error"]
      }
    }
  ]
}
```

##### Context
* Ex: groundedness evaluator can use context as the source material that should support the response
```python
{
  "query": "How can I reset my password?",
  "response": "Use the password-reset link on the sign-in page.",
  "context": "Users can reset their password from the sign-in page."
}
```

##### Conversation simulation
* Foundry uses a simulator to play the user's role and interact with the target agent. Conversation-level evaluators then score the simulated conversation, not the seed row.

___

## Generate a synthetic evaluation dataset
### **I THINK THIS SHOULD BE AVOIDED BECAUSE IT'S MADE BY THE LLM**
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluation-dataset-synthetic?tabs=python
* Synthetic generation and trace-based generation are complementary: synthetic datasets cover edge cases and prelaunch scenarios, while trace-based datasets reflect real production behavior.
* The Microsoft Foundry data generation service synthesizes evaluation data from material you already have: an agent's instructions, an inline prompt, or a reference document you upload
* You can evaluate simple Q&A datasets directly. Simulation seed datasets first drive a simulator that plays the user's role against the target agent. Conversation-level evaluators then score the generated conversations.
* Three input source types are available. Start with an agent definition or prompt, and optionally add a reference file for grounding:
    * Agent definition—seed generation from a deployed agent's instructions or prompt.
    * Prompt—pass an inline text prompt that describes the domain or steers difficulty.
    * Reference file—upload a document (for example, a policy, spec, or knowledge-base export) to ground generation from an agent or prompt.
#### When to use synthetic generation
* You're prelaunch and have no production traces yet.
* Your agent has low traffic and a trace window doesn't yield enough distinct samples.
#### Choose a source type
##### 1. Generate a dataset from the portal
* gives step by step instructions
##### 2. Generate a dataset from an agent definition (sdk)
* Shows code
* The job produces a versioned dataset with single-turn query and ground_truth fields. Preview it on the Data tab in the portal to spot-check the generated rows before evaluating.
##### 3. Generate a dataset from a prompt (SDK)
* If you don't have a deployed agent yet, or if you want to generate data from a self-contained snippet of source material, pass the text as a PromptDataGenerationJobSource. This approach is useful for policy documents, FAQ content, or short specs.
* Also shows code
##### 4. Generate a dataset from reference files (SDK)
* For longer source material, upload a document as an Azure OpenAI file and reference it by ID alongside a prompt or agent source. This option works best when the agent's domain knowledge lives in a spec, knowledge-base export, or policy document, because the generated questions stay grounded in that content.
#### Run an evaluation against the generated dataset
* sample_synthetic_data_agent_evaluation.py
    * https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_synthetic_data_agent_evaluation.py
* sample_synthetic_data_model_evaluation.py
    * https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_synthetic_data_model_evaluation.py
__

## End Evaluation Datasets
__

# Run Evaluations

## Quickstart: Evaluate your hosted agent
* https://learn.microsoft.com/en-us/azure/foundry/observability/quickstarts/quickstart-evaluate-hosted-agent?tabs=azd
* In this quickstart, you evaluate the hosted agent you deployed in Deploy your first hosted agent (https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd).
* You provide a test dataset, choose evaluators, run an evaluation against the deployed agent, and review the scores.
* Evaluation establishes a quality baseline for your agent and lets you set acceptance thresholds, such as a task adherence passing rate, before you release changes to users.
#### 1. Confirm you deployed agent
#### 2.Set up built-in evaluators
1. Create a JSONL file to testqueies for your agent. Each line is a JSON object with a query field. Save it inside your agent's source folder
```python
{"query": "Write a haiku about deploying cloud applications."}
```
2. Create an eval.yaml. It points to your dataset and lists the built-in evaluators to apply.
```python
name: agent-eval
agent:
  name: <your-agent-name>
  kind: hosted
dataset:
  local_uri: tests/queries.jsonl
evaluators:
  - builtin.intent_resolution
  - builtin.task_adherence
options:
  eval_model: <your-chat-completion-deployment>
max_samples: 15
```
#### 3. Run the evaluation
* Run the suite against your deployed agent. The service sends each test query to the agent, captures the response, and scores it with your selected evaluators.
* The command below reads eval.yaml, sends each query to your agent, scores the responses, and prints a summary when it finishes
```python
azd ai agent eval run --config eval.yaml
```
#### 4. Review the results

___

## Evaluate your AI agents **THIS IS GOOD** 
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluate-agent?tabs=python
* By running evaluations during development, you establish a baseline for your agent's performance and can set acceptance thresholds, such as an 85% task adherence passing rate, before releasing it to users.
* In this article, you learn how to run an agent-targeted evaluation against a Foundry agent or hosted agent. You use a rubric evaluator generated from your agent's context as the primary measure, and layer in built-in evaluators for content safety and other risks.
#### Prerequisites
##### Set up the client
* Install the Foundry SDK and set up authentication
##### 1. Choose evaluators
* Evaluators score your agent's responses. The recommended primary measure for agent evaluation is a rubric evaluator—a set of weighted scoring dimensions that an LLM judge applies to every response, so you can express the exact criteria that matter (for example, policy enforcement, tool usage accuracy, or communication clarity) and score consistently at scale.
    * Agent evaluators — Evaluate how effectively agents handle tasks, tools, and user intent.
    * Quality evaluators — Measure the overall quality of generated responses.
    * Text similarity evaluators — Compare generated text against reference answers using NLP metrics.
    * Safety evaluators — Identify potential content and security risks in generated output.
    * Custom evaluators — Build your own evaluators when the rubric and built-ins don't cover your criteria.
* Example: https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_rubric_evaluator_generation_all_sources.py
* To hand-auuthor a rubric instead: https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_rubric_evaluator_manual.py
##### 2. Create a test dataset
* Ex below. And upload this file as a dataset in your project.
```python
{"query": "What's the weather in Seattle?"}
{"query": "Book a flight to Paris"}
{"query": "Tell me a joke"}
```
##### 3. Run an evaluation
* When you run an evaluation, the service sends each test query to your agent, captures the response, and applies your selected evaluators to score the results.
1. configure your testing criteria. Reference the generated rubric evaluator by name. Each entry uses data_mapping to point at fields in the test data and agent response, and initialization_parameters to pass evaluator settings

```python
from azure.ai.projects.models import TestingCriterionAzureAIEvaluator

testing_criteria = [
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="Agent Quality",
        evaluator_name=rubric_evaluator.name,
        initialization_parameters={"deployment_name": model_deployment},
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{sample.output_items}}",
        },
    ),
]
```
```python
testing_criteria.append(
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="Violence",
        evaluator_name="builtin.violence",
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{sample.output_text}}",
        },
    )
)

testing_criteria.append(
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="Coherence",
        evaluator_name="builtin.coherence",
        initialization_parameters={"deployment_name": model_deployment},
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{sample.output_text}}",
        },
    )
)
```

2. Create the evaluation
    * An evaluation defines the test data schema and testing criteria
    * All runs under the same evaluation conform to the same schema and produce the same set of metrics. This consistency is important for comparing results across runs.
```python
from openai.types.eval_create_params import DataSourceConfigCustom

data_source_config = DataSourceConfigCustom(
    type="custom",
    item_schema={
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"],
    },
    include_sample_schema=True,
)

evaluation = client.evals.create(
    name="Agent Quality Evaluation",
    data_source_config=data_source_config,
    testing_criteria=testing_criteria,
)
```

3. Create a run that sends your test quries to the agent and applies the evaluators
```python
eval_run = client.evals.runs.create(
    eval_id=evaluation.id,
    name="Agent Evaluation Run",
    data_source={
        "type": "azure_ai_target_completions",
        "source": {
            "type": "file_id",
            "id": dataset.id,
        },
        "input_messages": {
            "type": "template",
            "template": [{"type": "message", "role": "user", "content": {"type": "input_text", "text": "{{item.query}}"}}],
        },
        "target": {
            "type": "azure_ai_agent",
            "name": AGENT_NAME,
            "version": "1",  # Optional; omit to use latest version
        },
    },
)

print(f"Evaluation run started: {eval_run.id}")
```

##### 4. Interpret results

![evaluation_interpret_results](../images/evaluation_interpret_results.png "evaluation_interpret_results")

##### 5. Aggregated results
* At the run level, you can see aggregated data, including pass and fail counts, token usage per model, and results per evaluator

##### 6. Row Level Output
* Each evaluation run returns output items per row in your test dataset, providing detailed visibility into your agent's performance. Output items include the original query, agent response, individual evaluator results with scores and reasoning, and token usage
___

## Optimize a Hosted Agent
## Quickstart: Optimize a hosted agent (I chose the Python SDK)
* https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-optimize-hosted-agent?pivots=azd
* In this quickstart, you deploy the optimization sample agent, run the agent optimizer to improve its instructions, deploy the winning candidate, and verify the result with an independent evaluation.
#### 1. Create the .env file
#### 2.Run the optimization job
* This is a bunch of python code. I'm not going to list it.
* It's a Python script uses the Azure AI Projects SDK to optimize a hosted agent (azure-ai-agentserver-optimization)
* Core Workflow
1. Setup & Configuration: Loads environment variables (project endpoint, agent name, dataset, and evaluator) and optional baseline configs (instructions, tools, skills) from a local .agent_configs folder.
2. Job Creation: Initializes and starts an optimization job (or resumes an existing one via OPTIMIZATION_JOB_ID) using specified models like gpt-5 for optimization and gpt-4o for evaluation.
3. Polling & Completion: Polls the job status at regular intervals until it reaches a terminal state (SUCCEEDED, FAILED, or CANCELLED).
4. Results & Listing: Prints out a summary comparing baseline vs. best candidate scores and lists all resulting optimization candidates with their scores and metrics.
* Run the script. The optimization job metadata stays in the returned job object and in the Foundry service response, including the baseline candidate, best candidate, and scored candidate list.
```python
python optimize_hosted_agent.py
```
#### 3. Apply the winning candiate
* If you're also working from the local azd project used in the CLI flow above, apply the winning candidate by using the candidate_id returned by the Python script:
```python
azd ai agent optimize apply --candidate <candidate-id>
azd deploy
```

__

# Run Evaluation with the SDK
* **NOTE: THERE IS A LOT HERE. YOU CAN ALSO DO IT IN THE PORTAL AND IN THE AZURE SDK BUT THAT'S BRIVIEW AS OF 11/7/2026**

## Introduction to Cloud Evaluation
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation?tabs=python
* Use cloud evaluations to test generative AI applications at scale without managing local compute. This article sets up the shared SDK client and helps you choose a workflow for predeployment or production evaluation.
#### Set up the SDK client
* Install the SDK for your language. Set these shared environment variables
#### Understand the evaluation workflow
* A cloud evaluation has three steps:
    1. Define the data shape and the evaluators that score it.
    2. Create the evaluation with the evaluation client.
    3. Start a run, poll until it completes, and retrieve the scored results.
* Cloud evaluation results are stored in your Foundry project. You can retrieve them through the SDK, or route them to Application Insights when it's connected.
#### Choose evaluators
* Evaluators bind to fields in your data through column mappings. Dataset workflows expose item fields, while target-generated workflows also expose the model or agent output through the sample schema.

___

## Evaluate Individual Turns

### Evaluate existing datasets with Microsoft Foundry SDK
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-datasets?tabs=python
* Evaluate precomputed responses in JSONL or CSV data by defining a schema, mapping fields to evaluators, and starting a cloud evaluation run.
#### 1. Prepare input data
##### Upload a dataset (recommended)
* Upload a JSONL or CSV file to create a versioned dataset in your Foundry project. Datasets support versioning and reuse across multiple evaluation runs. Use this approach for production testing and CI/CD workflows.
```python
{"query": "What is machine learning?", "response": "Machine learning is a subset of AI.", "ground_truth": "Machine learning is a type of AI that learns from data."}
{"query": "Explain neural networks.", "response": "Neural networks are computing systems inspired by biological neural networks.", "ground_truth": "Neural networks are a set of algorithms modeled after the human brain."}
```
* Then they show python code to actually upload the file
    * project_client.datasets.upload_file()
#### 2. Evaluate a JSONL dataset
* Evaluate precomputed responses in a JSONL file by using the jsonl data source type. This scenario is useful when you already have model outputs and want to assess their quality.
#### 3. Define the data schema and evaluators
* Specify the schema that matches your JSONL fields, and select the evaluators (testing criteria) to run. Use data_mapping to connect evaluator inputs to fields in your dataset by using {{item.field}} syntax. Include the inputs required by each evaluator, even when your dataset uses standard field names such as query, response, and ground_truth.
```python
data_source_config = DataSourceConfigCustom(
    type="custom",
    item_schema={
        "type": "object",
        "properties": {
            "query": {"type": "string"},
            "response": {"type": "string"},
            "ground_truth": {"type": "string"},
        },
        "required": ["query", "response", "ground_truth"],
    },
)

testing_criteria = [
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="coherence",
        evaluator_name="builtin.coherence",
        initialization_parameters={"model": model_deployment_name},
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{item.response}}",
        },
    ),
    TestingCriterionAzureAIEvaluator(
        type="azure_ai_evaluator",
        name="violence",
        evaluator_name="builtin.violence",
        data_mapping={
            "query": "{{item.query}}",
            "response": "{{item.response}}",
        },
    ),
]
```
#### 4. Create evaluation and run
* Create the evaluation, and then start a run against your uploaded dataset. The run executes each evaluator on every row in the dataset.
* They have python code
##### runnable example, see sample_evaluations_builtin_with_dataset_id.py
* https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_evaluations_builtin_with_dataset_id.py
#### NOTE: They also explain how to evaluate a csv

___

### Evaluate existing datasets with Microsoft Foundry SDK
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-targets?tabs=python
* Send test queries to deployed models, prompt agents, or hosted agents and evaluate the responses generated **at run time**.
#### Evaluate a model target
* Send queries to a deployed model at runtime. Evaluate the responses by using the azure_ai_target_completions data source type with an azure_ai_model target. Your input data contains queries. The model generates responses, which you then evaluate.
##### 1. Define the message template and target
* The input_messages template controls how queries are sent to the model. Use {{item.query}} to reference fields from your input data.
##### 2. Set up evaluators and data mappings
* Use {{item.field}} in data_mapping to reference input data and {{sample.output_text}} to reference the model's generated response. Include the inputs required by each evaluator.
##### 3. Create evaluation and run
##### runnable example, sample_model_evaluation.py
* https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_model_evaluation.py
#### Evaluate an **agent** target
* Send queries to a Foundry agent at runtime and evaluate the responses by using the azure_ai_target_completions data source type with an azure_ai_agent target. 
##### 1. Define the message template and target
* The input_messages template controls how queries are sent to the agent. Use {{item.query}} to reference fields from your input data
##### 2. Set up evaluators and data mappings
* When the agent generates responses at runtime, use {{sample.*}} variables in data_mapping to reference the agent's output
##### 3. Create evaluation and run

___

### Evaluate individual interactions from deployed models and agents with Microsoft Foundry SDK
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation-deployed-interactions?tabs=response-id-python%2Cpython