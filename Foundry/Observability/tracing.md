# Tracing

## Agent tracing overview
* https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-agent-concept
* Microsoft Foundry provides an observability platform for monitoring and tracing AI agents. It captures key details during an agent run, such as inputs, outputs, tool usage, retries, latencies, and costs
#### OpenTelemetry in Foundry
* OpenTelemetry (OTel) provides standardized protocols for collecting and routing telemetry data.
#### Trace key concepts
* Traces: Capture the journey of a request or workflow through your application by recording events and state changes (function calls, values, system events)
* Spans: Building blocks of traces, representing single operations within a trace. Each span captures start and end times, attributes, and can be nested to show hierarchical relationships, so you can see the full call stack and sequence of operations.
* Attributes: Attributes are key-value pairs attached to traces and spans, providing contextual metadata such as function parameters, return values, or custom annotations. These enrich trace data, making it more informative and useful for analysis.
* Semantic conventions: OpenTelemetry defines semantic conventions to standardize names and formats for trace data attributes, making it easier to interpret and analyze across tools and platforms. To learn more, see the OpenTelemetry GenAI semantic conventions.
* Trace exporters: Trace exporters send trace data to backend systems for storage and analysis. In Foundry, traces are stored in **Azure Monitor Application Insights.**
#### tracing captures:
* User inputs and agent outputs.
* Tool usage, including tool calls and results.
* Token consumption.
* Time signals such as duration and latency.

___

## Quickstart: Trace your hosted agent
* https://learn.microsoft.com/en-us/azure/foundry/observability/quickstarts/quickstart-tracing-hosted-agent?tabs=azd
* The hosting libraries (azure-ai-agentserver-responses and azure-ai-agentserver-invocations) smoothly integrate the Microsoft OpenTelemetry distro, which provides out-of-the-box instrumentation for Microsoft Agent Framework and LangChain, and exports traces to Application Insights. 
* Tracing gives you visibility into how your agent handles each request so you can debug issues, monitor latency, and understand agent behavior before releasing changes to users.
#### Step 1: Invoke your agent
* Generate trace data by sending a request to your deployed agent.
#### Step 2: View traces in the Foundry portal

##### Trajectory
![trajectory](../images/trajectory.png "trajectory")

##### User View
![user_view](../images/user_view.png "user_view")

__

## Set up tracing in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-setup?tabs=python
* There's stuff in terms of setting it up and connecting things that I'm skipping
#### Server-side traces in the Foundry portal
* Start with server-side traces. Foundry logs traces for common agent and workflow scenarios without changing your code.
    * Foundry automatically logs server-side traces for Prompt agents, Host agents, and workflows in the Foundry portal. After tracing is enabled in your Foundry project, you have access to out-of-the-box traces for the past 90 days.
#### View and analyze traces
##### View traces in Azure Monitor
##### View conversation results
* A Conversation is the persistent context of an end-to-end dialogue history between a user and an agent. In the Foundry portal, you can view Conversation results for your agent run out of the box along with traces on the Traces page.
* Search by Response ID or by a Trace ID that maps to this conversation. Then select a Conversation ID to review:
    * Conversation history details
    * Response information and tokens in a run
    * Ordered actions, run steps, and tool calls
    * Inputs and outputs between a user and an agent

## Review agent interactions with Trace Replay (preview)
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-replay
* Trace Replay in Microsoft Foundry enables you to inspect, navigate, and analyze conversation traces from agent runs. It can be accessed from any page that references a Conversation ID or Trace ID. Traces can be visualized as a User view for reviewing the user's perspective of the agent interactions, or a Trajectories view for understanding span hierarchy and timing.
#### Trajectories view
* The Trajectories view renders the trace as a hierarchical tree, showing every step in the user and agent interaction — including agent reasoning, tool calls, and conversation turns. Each span displays a waterfall bar that can be measured by either duration or token cost, making it straightforward to compare the relative expense of each step.
#### User view
* The User view presents the trace as a chat-based visualization of the interactions between the user and agent, reflecting what the end user would have experienced.
#### replay a conversation
* The Playthrough control replays the entire conversation sequentially, keeping the Trajectories view, User view, and span detail panel in sync as each step is highlighted.

___

## Add client-side tracing to Foundry agents (preview)
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-client-side?tabs=python%2Ccustom-attributes-python
* Client-side tracing extends that visibility into your own application code.
* Client-side tracing extends that visibility into your own application code. By instrumenting your agent application with OpenTelemetry, you can capture spans for model calls, tool invocations, and custom logic
* In this article, you learn how to:
    * Install the required OpenTelemetry tracing packages.
    * Enable GenAI tracing instrumentation for agent applications.
    * Export traces to Azure Monitor, the console, or an OTLP-compatible backend.
    * Enable content recording to capture message contents.
    * Enable trace context propagation for distributed tracing (Python).
    * Trace custom functions.
#### 1. Install tracing packages
#### 2. Enable GenAI tracing
#### 3. Export traces to Azure Monitor
* Send traces to Azure Application Insights so they appear in the Foundry portal's Traces view and in Azure Monitor.
#### 4. Enable content recording
#### 5. Disable automatic instrumentation (Python)
#### 6. Trace binary data (Python)
#### 7. Enable trace context propagation (Python)
* Trace context propagation allows client-side spans to correlate with server-side spans from Azure OpenAI and other Azure services.
#### 8. Control baggage propagation (Python)
#### 9. Trace custom functions
#### 10. Add custom attributes to spans
* Create a custom SpanProcessor to inject metadata like session IDs into every span

___

## Convert agent traces into evaluation datasets
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-to-dataset?tabs=python
* This article covers trace-based dataset generation.
* Production traces are the most representative source of how your agent behaves with real users. This article shows you how to use data generation in Microsoft Foundry to turn the traces your agent already emits into a curated, versioned dataset you can evaluate against.
* Set max_samples to use intelligent sampling to select a representative subset, omit it to process matching traces without sampling, or provide specific trace IDs.
* Converting traces into a dataset closes the agent improvement loop: the production behavior you capture through tracing becomes the test set you use to measure and improve quality.
* production traces reflect real user behavior
* synthetic generation covers prelaunch scenarios and edge cases
#### Intelligent sampling
* When you set max_samples, the service doesn't just randomly sample from the selected window. It autoselects a representative subset by using intelligent sampling.
* This process matters because evaluations are expensive and most raw traces add little signal. A representative set produces better signal at lower cost than evaluating everything
* Intelligent sampling makes trace selection practical at production scale, so you get evaluation-ready datasets without writing custom filtering or deduplication code.
* Intelligent sampling uses the same trace-selection algorithm across three experiences in Foundry:
    * Creating a dataset from traces - covered in this article.
    * Creating a trace-based evaluation - evaluate against existing traces with a representative sample from the selected time range.
    * Generating a rubric evaluator from production traces - the same sampling algorithm selects traces used as input.
* NOTE: Use a representative time window. A seven-day window usually captures enough variety. Narrow windows around a known incident are useful for building targeted regression sets.
#### Generate an evaluation dataset from traces (SDK)
* Drive your deployed agent with realistic traffic, and then use those conversations to build an evaluation dataset. Define a time window or explicit trace IDs, point at your agent, configure sampling and private-content redaction, choose how to write the output dataset, and submit the job.
* They have code to do it but I'm not putting it here
    * The job produces a versioned dataset registered in your project. When you set max_samples, the number of rows is capped by that value but might be lower if the window doesn't contain enough distinct, high-quality traces after intelligent sampling.
#### Run an evaluation against the generated dataset
* The generated dataset uses the standard query-response schema, so it works directly with the evaluation APIs.
* Pass the dataset's name and version (or its id) to your evaluation run.
* complete runnable example that generates an evaluation dataset from traces
    * https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/datasets/sample_dataset_generation_job_traces_for_evaluation.py
#### Manage data generation jobs
* Use project_client.datasets APIs to list, inspect, cancel, and delete data generation jobs.

___

## Annotate traces with human feedback (preview)
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-annotations
* Add thumbs up or thumbs down annotations to traces in Microsoft Foundry to capture human quality signals on individual agent interactions. Trace annotations let you mark whether an agent response was helpful or unhelpful, and they appear inline on the trace detail page so you can quickly identify patterns in agent behavior.
* Two workflows
    1. Builder Annotations: Builders and domain experts annotate traces from the Foundry portal while reviewing agent interactions. These annotations are automatically tagged with a source of builder.
    2. End user feedback: Log annotations programmatically from your application when end users provide thumbs up or thumbs down feedback. These annotations carry a source of end_user and appear on the trace page alongside builder annotations.
#### Annotate traces in the Foundry portal
* It just shows you how to do it w/ a screen shot
#### Score editing
* Multiple users can each have their own annotation of the same type on the same trace.
* Prior annotations aren't deleted in Application Insights. New annotations are appended, and the portal displays all annotations in the Annotation history section of the annotation panel.
#### Log end user feedback as trace annotations
##### Annotation attribute schema
* It's a whole bunch of attributes, value and descriptions. A few are:
| Attribute | Value | Description |
| --- | --- | --- |
| gen_ai.evaluation.name | task_completion | Evaluation metric name |
| gen_ai.evaluation.score.value | 1.0 (thumbs up) or 0.0 (thumbs down) | Numeric score |
| microsoft.gen_ai.evaluation.actor.type | "human" | Indicates the annotation was submitted by a human reviewer, distinguishing it from automated evaluations |
#### View annotations on the trace page
* After you add annotations (from the portal or programmatically), they appear on the trace detail page.
    * It then gives you the steps to get to it
#### Query annotations in Application Insights
* All annotations are published to Azure Monitor / Application Insights and attached to the original trace. You can query annotations by using Kusto Query Language (KQL) to analyze feedback patterns, build dashboards, or set up alerts.

___

## Restrict access to sensitive content in Microsoft Foundry traces (preview)
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-sensitive-content
* I'm not going too deep into this
* Microsoft Foundry traces can capture sensitive information such as prompts, model responses, system instructions, and tool calls. This information can include personally identifiable information (PII) or protected health information (PHI). To restrict access to this content, Foundry stores it in a dedicated table that you can protect by using Azure role-based access control (RBAC).
* This article summarizes the steps to route sensitive content to the dedicated table and restrict access to it, separately from the rest of your trace telemetry.
#### Route sensitive content to the dedicated table
#### Grant read access to authorized identities