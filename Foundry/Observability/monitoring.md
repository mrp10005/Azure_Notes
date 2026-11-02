# Observability

## Microsoft Foundry Notification Center
* https://learn.microsoft.com/en-us/azure/foundry/concepts/concept-notification-center

#### When to use the Notification Center
* Catch high-severity Microsoft Defender for Cloud security alerts on your agents or infrastructure.
* Track Azure Policy or guardrail compliance issues across your projects.
* Know when long-running evaluation or training jobs finish or fail.
___

## Monitor agents with the Agent Monitoring Dashboard
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/how-to-monitor-agents-dashboard?tabs=python
* dashboard helps you understand token usage, latency, success rates, and evaluation outcomes for production traffic.

#### Connect Application Insights
* Agent Monitoring Dashboard reads telemetry from the Application Insights resource connected to your Foundry project
* They showed a screenshot of Foundry --> Agents --> Monitor
    * This showed:
        1. Operational Metrics: Track changes in operational metrics, highlighting the largest increases and decreases across agent activity, throughput, escalation ratios and error rates.
            1. Estimated cost
            2. Total token usage
            3. Count of agent runs per day:
                1. Started
                2. Failed
                3. Completed
            4. Total calls and agent runs per day: How often each agent was activated and how many tools it invoked
            5. Runs and token metrics: Shows how often the agent was called and how many tokens were consumed.
            6. Error rates: Shows the proportion of requests that resulsted in failures or invalid outputs.
        2. Evaluations
            1. Coherence
            2. Fluency
            3. View details
        3. Scheduled Evaluations
            1. Violence
            2. Sexual
            3. Self_harm
        4. Scheduled red teaming run issues:
            1. task_adherence
            2. prohibited_actions
            3. ungrounded_attributes
#### Under stand the dashboard metrics
* Token usage: High token usage might indicate verbose prompts or responses that could benefit from optimization.
* Latency: Latency above 10 seconds might indicate model throttling, complex tool calls, or network issues.
* Run success rate: The percentage of runs that complete successfully. A rate below 95% warrants investigation into failed runs.
* Evaluation metrics: Scores produced by evaluators that run on sampled agent outputs.
* Red teaming results: Outcomes from scheduled red team scans, if enabled. Failed scans indicate potential security risks that require remediation.

#### Set up continuous evaluation
* **NOTE: They have code to do this**
* Here is some code they have: https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_continuous_evaluation_rule.py
1. Assign permissions for continuous evaluation
2. Create an agent
3. Create a recurring evaluation
```python
from azure.ai.projects.models import (
    EvaluationRule,
    ContinuousEvaluationRuleAction,
    EvaluationRuleFilter,
    EvaluationRuleEventType,
)

data_source_config = {"type": "azure_ai_source", "scenario": "responses"}
testing_criteria = [
    {"type": "azure_ai_evaluator", "name": "violence_detection", "evaluator_name": "builtin.violence"}
]
eval_object = openai_client.evals.create(
    name="Continuous Evaluation",
    data_source_config=data_source_config,  # type: ignore
    testing_criteria=testing_criteria,  # type: ignore
)
print(f"Evaluation created (id: {eval_object.id}, name: {eval_object.name})")

// Create scheduled recurring evaluation by creating the schedule.

trace_source: dict = {
    "type": "agent_filter",
    "agent_name": agent_name,
    "start_time": start_time,
    "end_time": end_time,
    "max_traces": args.max_traces
}

eval_run_object = {
    "eval_id": eval_object.id,
    "name": "trace_eval_with_smart_filter",
    "data_source": {
        "type": "azure_ai_trace_data_source_preview",
        "trace_source": trace_source,
    },
}

print("Creating Schedule for agent trace evaluation")

schedule = Schedule(
    display_name="Agent Trace Evaluation Eval Run Schedule",
    enabled=True,
    trigger=RecurrenceTrigger(interval=1, schedule=DailyRecurrenceSchedule(hours=[9])),  # Every day at 9 AM
    task=EvaluationScheduleTask(eval_id=eval_object.id, eval_run=eval_run_object),
)
schedule_response = project_client.beta.schedules.create_or_update(
    schedule_id="agent-trace-eval-run-schedule-9am", schedule=schedule
)

print(f"Schedule created for agent trace evaluation: {schedule_response.schedule_id}")

// Create continuous recurring evaluation by creating evaluation rule.

continuous_eval_rule = project_client.evaluation_rules.create_or_update(
    id="my-continuous-eval-rule",
    evaluation_rule=EvaluationRule(
        display_name="My Continuous Eval Rule",
        description="An eval rule that runs on agent response completions",
        action=ContinuousEvaluationRuleAction(eval_id=eval_object.id, max_hourly_runs=100),
        event_type=EvaluationRuleEventType.RESPONSE_COMPLETED,
        filter=EvaluationRuleFilter(agent_name=agent.name),
        enabled=True,
    ),
)
print(
    f"Continuous Evaluation Rule created (id: {continuous_eval_rule.id}, name: {continuous_eval_rule.display_name})"
)
```

## Use Insights in Foundry (preview)
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/agent-insights
* Insights in Foundry analyzes traces from your production agents and organizes recurring behavior into reviewable Insights.
* Each Insight can include representative traces, affected agent versions, a likely cause, and a recommended next action.
* Use this to answer these questions:
    * What important behavior is happening repeatedly?
    * Which agents, versions, or conversations are affected?
    * What trace evidence supports the Insight?
    * What should I investigate, evaluate, or improve next?
#### 1. Choose a supported judge model
* Newest GPT model is best

#### 2. Choose a suitable agent
* Start with one production agent that has:
    * A technical owner who can review the agent's traces and Insights.
    * Representative successful and unsuccessful traffic.
    * Stable agent and version identities in telemetry.
    * Repeated traffic from which patterns can emerge.

#### 3. How Insights in Foundry works
* Insights in Foundry uses trace data from the Azure Monitor Application Insights resource connected to your Foundry project
* Agent production traffic
  -> OpenTelemetry traces in Application Insights
  -> recurring behavior analysis
  -> Insight with evidence and likely cause
  -> human review
  -> evaluation, optimization, owner routing, or no action
  -> continued monitoring

##### 3b. Information in an Insight
1. Title: A concise description of the recurring behavior or regression.
2. Category: One of the following categories: Context & memory, Cost & tokens, Hallucinations, Latency, Output quality, Reliability errors, Security & risk, or Tool call failures.
3. Severity: The potential impact of the Insight, displayed as High, Medium, or Low. Severity provides decision support and doesn't replace your organization's risk assessment.
4. Status: The current state of the Insight, such as Active.
5. Agent version and recency: The agent version represented in the evidence and the time when the Insight was created.
6. Description: An AI-generated explanation of the observed behavior and likely cause.
7. Linked traces: The broader cohort associated with the Insight.
8. Highlighted traces: Representative examples selected for review, including a summary, duration, and token count.
9. Proposed action or fix: A recommended investigation or improvement path. Availability and specificity vary by Insight and configuration.

##### 3c. Configure Insights analysis
* Under Instructions, enter any additional guidance for the analysis. For example:
    * Prioritize unexpected token usage or cost spikes.
    * Focus on failures that prevent users from completing a task.
    * Identify responses that are unclear or not human-readable.
    * Ignore low-severity issues.
    * Flag repeated tool calls that add latency without improving the result.

![insights_analysis](../images/insights_analysis.png "insights_analysis")

#### 4. Run an Insights scan in the portal
##### 4b. Review generated Insights
* Insights tab shows generated Insights for the selected agent.

![generated_agent_insights](../images/generated_agent_insights.png "generated_agent_insights")

* Select Metrics to open a dashboard with:
    * Active and total insights.
    * Traces and runs analyzed.
    * Token usage and estimated cost.
    * Insight trends over time.
    * Insights grouped by category.
    * Severity distribution.
* The Insights generation history window includes both on-demand and scheduled runs. For each run, you can review its status, start and end times, duration, token usage, traces analyzed, new Insights, and updated Insights.
* Start with an Insight that:
    * Affects an important user or business workflow.
    * Has enough linked traces to indicate repetition.
    * Includes representative traces that your team understands.
    * Describes a behavior that the agent owner can confirm or challenge.

##### 4c. Validate an Insight
* Review its evidence before taking action.
1. Open the Insight.
2. Read the description and proposed fix.
3. Confirm the agent version, category, severity, status, and creation time.
4. Expand the highlighted traces.
5. For each highlighted trace, review its summary, duration, and token count. Then open the trace to verify the cited behavior.
6. Compare problematic examples with healthy traces.
7. Decide whether the behavior is real, important, correctly grouped, and assigned to the correct owner for further validation.

#### 5. Take action on a confirmed Insight
1. Investigate traces
    * Open the highlighted or filtered trace cohort to review the complete execution path, including model operations, tool calls, timing, errors, and agent output.
2. Add evaluation coverage
    * If the Insight confirms an important expected behavior, create or update an evaluator or dataset so you can test the behavior explicitly before and after future changes.
3. Review a proposed improvement
* Example of Insights on an agent
    * Description of what happened.
        * Ex: "support.dispatch called the only configured tool, recover_ticket, with emtpy arguments; after it returned an unknown error, dispatch immediately issued the same recover_ticket call again with no changed arguments, validation, or alternate recover path. The identical retry also failed, leaving the run in error."
    * Proposed fix:
        * "Modify support dispatch's recover_ticket error handling path to validate that required recovery arguments are present before calling recover_ticket, and block calls with an empty argument payload. On an unknown recover_ticket error, permit at most one retry only after a defined backoff and only if the retry payload or relevant request state has changed; otherwise terminate with a structured failure outcome."
* Some Insights include a proposed prompt or code change. Review the proposal against:
    * The highlighted traces.
    * The intended agent behavior.
    * Healthy control traces.
    * Security and policy requirements.
    * Tests and evaluation datasets.
    * Your normal source-control, review, and deployment process.
4. Prompt agent proposed fix
* For a Prompt agent, the proposed fix can show a side-by-side diff of the agent instructions (meaning updated prompt)

![agent_instructions](../images/agent_instructions.png "agent_instructions")

5. Code-based Hosted agent proposed fix

![code_based_agent_proposed_fix](../images/code_based_agent_proposed_fix.png "code_based_agent_proposed_fix")

6. Route a dependency or platform issue
* Use Azure Monitor for infrastructure availability, dependency health, quotas, throttling, and other operational incident workflows.

7. Resolve, dismiss, or monitor recurrence
* Where supported, use the Insight status to record that an Insight is active, resolved, or dismissed. Before marking an Insight resolved, verify the change against new production evidence or a relevant evaluation.

#### 5. Use the code samples
* **NOTE: They show code**
* Repo: https://github.com/Azure/azure-sdk-for-python/blob/fedc3ab96021c2b0d42496cb4ddf0c476f77b63d/sdk/ai/azure-ai-projects/samples/agent_insights/sample_agent_insights_scheduled.py
1. Set up the python client
2. Run analysis on demand
3. Review and resolve an insight
4. Run analysis on a schedule

## Log end user feedback (preview)
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/log-end-user-feedback
* Code they have to do it:
    * https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_human_evaluations.py
* Capture end user feedback, such as thumbs up or thumbs down reactions or numeric rating scales, from your AI application and route it to your observability backend by using OpenTelemetry (OTel) semantics. When you log user feedback, you can correlate subjective quality signals with trace data, measure user satisfaction over time, and drive continuous improvement of your agents and models
* Thumbs up or thumbs down: Record binary user approval signals that tie to a specific agent response.
* Rating scale: Capture numeric scores, such as 1–5 stars, to quantify user satisfaction.
* Trace correlation: Each feedback event links back to the originating trace and span, so you can drill down from aggregate satisfaction metrics to individual interactions.
* Standard OTel transport: Feedback events use the OpenTelemetry Events API, so they're exported through your existing OTel pipeline to Application Insights or any compatible backend.
* Each human evaluation is emitted as a *gen_ai.evaluation.result* event

## Monitor model deployments in Microsoft Foundry Models
* https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/monitor-models
* I already have all of this. This is just specific to Foundry. *This uses Azure Monitor metrics and logs to track availability, performance and usage for model deployments in Foundry Models. Azure Monitor automatically collects and aggregates metrics and logs from your Foundry Models deployments, so you can view real-time performance data and set up alerts for issues.*
1. Metrics
    1. Model - Requests
        1. Model Availability Rate: Availability percentage with the following calculation: (Total Calls - Server Errors)/Total Calls. Server Errors include any HTTP responses >=500.
        2. Model Requests: Number of calls made to the model inference API over a period of time.
    2. Models - Latencyy
        1. Time To Response
        2. Normalized Time Between Tokens
    3. Models - Usage
        1. Input Tokens
        2. Output Tokens
        3. Total Tokens
        4. Tokens Cache Match Rate
        5. Provisioned Utilization
        6. Provisioned Consumed Tokens
2. Logs
* Resource logs provide insight into operations that were done by an Azure resource. Logs are generated automatically, but you must route them to Azure Monitor logs to save
1. RequestResponse: status codes and latency
2. Trace: Detailed trace logs for debugging model inference calls.
3. Audit: Administrative operations such as deployments, configuration changes, and access control events.

___

## Monitor model router in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/monitor-model-router
* Model router observability helps you verify routing behavior and investigate latency, errors, fallback, and session affinity (sending multiple requests from the same conversation to the same model) for individual requests. 
* The preview metadata includes a routing_trace that describes model attempts and a session_affinity object that describes whether model router initialized, retained, or switched a model association.

#### 1. Understand the response envelope
* Use the top-level model field and the optional model_selection_details object together to understand how the model router handled a request

#### 2. Inspect routing attempts and fallback
* Send a Chat Completions request through the model router deployment. The response includes the completion and, when available, routing metadata

#### 3. Review the routing trace
* They showed code but it contains:
    * mode is the routing mode returned for the request.
    * routing_trace contains the routing entries returned for the request.
    * latency_ms is the latency reported for a routing-trace entry.
    * attempts lists model attempts in order.
    * Each attempt contains a model and an HTTP status in result.status.

#### 4. Parse routing and fallback information
* After the Chat Completions request returns response, inspect the serving model and model selection details
* They wrote code but here's the output:

```python
--- Chat Completions Response ---
Response:Pike Place Market is Seattle's most popular tourist destination.
Usage: 29 prompt + 278 completion = 307 total tokens

Routed to model: example-model-b
--- Model Selection Details ---
Routing mode: balanced
Routing decision 1 (latency: 19 ms)
   Attempt 1: example-model-a - HTTP 404 (failed)
      Error: NotFound - The request failed.
   Attempt 2: example-model-b - HTTP 200 (selected)
```

#### 5. Interpret session affinity metadata
1. Send related conversation turns
    * Send the first request, append its response and a new user message to the conversation history, and send the next request with the same session affinity configuration
2. Review session affinity metadata

| Field | Value | Meaning |
|---| --- | --- |
| mode | sticky | Model router attempts the associated eligible model first.|
| source | session_id_payload or session_id_header | The request body or header supplied the session ID. The response doesn't return the identifier.|
| decision | initialize | No previous association was available, and the intially selected model served the response |
| decision | retain | The associated model served the response |
| decision | switch | A different model served because of eligibility or fallback |

3. Parse the affinity decision
* A typical two-turn run produces output similar to the following example:
```python
--- First turn ---
Serving model: example-model-a
Routing mode: balanced
Affinity mode: sticky
Affinity source: session_id_payload
Affinity decision: initialize
Response:
<first-response>

--- Second turn ---
Serving model: example-model-a
Routing mode: balanced
Affinity mode: sticky
Affinity source: session_id_payload
Affinity decision: retain
Response:
<second-response>
```

4. Diagnose an affinity switch
* The session_affinity and routing_trace signals complement each other and can appear in the same response. When decision is switch, check the top-level model field to identify the serving model and routing_trace to understand the attempts or fallback that caused the change