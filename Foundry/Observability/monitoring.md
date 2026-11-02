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
