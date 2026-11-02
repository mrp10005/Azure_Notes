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