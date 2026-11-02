# Tracing

## Agent tracing overview
* https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-agent-concept
* Microsoft Foundry provides an observability platform for monitoring and tracing AI agents. It captures key details during an agent run, such as inputs, outputs, tool usage, retries, latencies, and costs
#### OpenTelemetry in Foundry
* OpenTelemetry (OTel) provides standardized protocols for collecting and routing telemetry data.
#### Trace key concepts
* Traces: Capture the journey of a request or workflow through your application by recording events and state changes (function calls, values, system events)
* Spans: Building blocks of traces, representing single operations within a trace. Each span captures start and end times, attributes, and can be nested to show hierarchical relationships, so you can see the full call stack and sequence of operations.
* Attributes: 