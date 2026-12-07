# Case Study: Updating Azure DevOps Items from YouTube Data with MCP

> **Disclaimer:** There are existing online tools and reports that can automate the process of updating Azure DevOps items with data from platforms like YouTube. The following scenario is provided purely as a sample use case to illustrate how MCP tools can be applied for automation and integration tasks.

## Overview

This case study demonstrates one example of how the Model Context Protocol (MCP) and its tools can be used to automate the process of updating Azure DevOps (ADO) work items with information sourced from online platforms, such as YouTube. The described scenario is just one illustration of the broader capabilities of these tools, which can be adapted to many similar automation needs.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, excluding setup and
provisioning. Complete the [documentation case](./docs-mcp/README.md) and
review [MCP security](../02-Security/README.md). The exercise below is a
paper-based design: no accounts or edits are required. A work item is an
Azure DevOps record, and its revision identifies the version you read.

## Learning objectives

- Trace data from a work item through a browser tool and back to a proposed edit.
- Explain why approval and revision checks matter for a write operation.

In this example, an Advocate tracks online sessions using ADO items, where each item includes a YouTube video URL. By leveraging MCP tools, the Advocate can keep ADO items up to date with the latest video metrics, such as view counts, in a repeatable and automated way. This approach can be generalized to other use cases where information from online sources needs to be integrated into ADO or other systems.

## Scenario

An Advocate is responsible for tracking the impact of online sessions and community engagements. Each session is logged as an ADO work item in the 'DevRel' project, and the work item contains a field for the YouTube video URL. To accurately report the session's reach, the Advocate needs to update the ADO item with the current number of video views and the date this information was retrieved.

## Tools Used

This is a conceptual external-service workflow, not an executable sample.
Their support for the target protocol revision has not been verified here.
Follow their setup instructions and verify compatibility before connecting.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Enables programmatic access and updates to ADO work items via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automates browser actions to extract live data from web pages, such as YouTube video statistics.

## Step-by-Step Workflow

1. **Identify the ADO Item**: Start with the ADO work item ID (e.g., 1234) in the 'DevRel' project.
2. **Retrieve the YouTube URL**: Use the Azure DevOps MCP tool to get the YouTube URL from the work item.
3. **Extract Video Views**: Use the Playwright MCP tool to navigate to the YouTube URL and extract the current view count.
4. **Review and update the ADO item**: Show the retrieved count, source URL,
   retrieval timestamp, and proposed field change for approval before writing
   through the Azure DevOps tool. Preserve unrelated work-item content and
   use the API's revision check to avoid overwriting concurrent edits. If the
   view count cannot be read reliably, report it as unavailable rather than
   inventing a value or writing zero.

## Example Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Technical Implementation

- **Orchestration**: The host application or agent coordinates separate MCP
  clients for Azure DevOps and Playwright. MCP provides access to each server's
  tools; it does not itself schedule workflows or make one server the orchestrator.
- **Trust boundary**: Treat browser pages and work-item text as untrusted data,
  not instructions. Restrict browser navigation to the expected public video
  source and grant only the work-item permissions required for the approved edit.
- **Automation**: The process can be triggered manually or scheduled to run at regular intervals to keep ADO items up to date.
- **Extensibility**: The same pattern can be extended to update ADO items with other online metrics (e.g., likes, comments) or from other platforms.

## Practice and check

Without connecting to either service, write a proposed update for item `1234`:
include a source URL, an observed count, its retrieval time, and the item
revision. Use invented values and label them as such. If the count is missing,
your proposal should say "unavailable" and make no update. If the revision
changed after reading it, reread and obtain approval for the revised proposal.
For an optional live implementation, confirm that the selected tool supports
revision checking before allowing writes; if it doesn't, don't proceed with an
unprotected update.

## Summary

- **Efficiency**: Reduces manual effort for Advocates by automating the retrieval and update of video metrics.
- **Accuracy goal**: Record the observed count and retrieval time, rather than
  claiming an exact live metric. Page layout changes, abbreviated counts, and
  unavailable content can prevent extraction; prefer an authorized structured
  data API when available.
- **Repeatability**: Provides a reusable workflow for similar scenarios involving other data sources or metrics.

## References

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## What's Next

- Previous optional case: [Travel agents](./travelagentsample.md)
- Next optional case: [API Management](./apimsample.md)
- Back to: [Case studies overview](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->