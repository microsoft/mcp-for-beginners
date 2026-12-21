# Kasẹtidi: Update Azure DevOps Items from YouTube Data with MCP

> **Disclaimer:** Some online tools and reports already dey wey fit automate how dem dey update Azure DevOps items with data from platforms like YouTube. We dey provide this scenario just as sample use case to show how dem fit use MCP tools for automation and integration work.

## Overview

Dis kasẹtidi dey show one example of how dem fit use Model Context Protocol (MCP) and im tools to automate how dem dey update Azure DevOps (ADO) work items with information wey come from online platforms, like YouTube. The scenario wey we describe na just one example of the wider things wey these tools fit do, and dem fit adapt am for plenty similar automation needs.

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, no include setup and
provisioning. Complete the [documentation case](./docs-mcp/README.md) and
review [MCP security](../02-Security/README.md). The exercise wey dey below na
design wey no need computer: you no need any account or make any edit. Work item na
Azure DevOps record, and im revision dey show the version wey you read.

## Wetín you go learn

- Trace how data dey move from work item go through browser tool and come back as proposed edit.
- Explain why approval and revision checks matter when you wan write changes.

For dis example, one Advocate dey track online sessions with ADO items, where every item get YouTube video URL. By using MCP tools, the Advocate fit keep ADO items up to date with the latest video metrics, like view counts, in a way wey dem fit repeat and automate. Dem fit adapt dis method for other uses where dem need join information from online sources with ADO or other systems.

## Scenario

One Advocate dey responsible to track the impact of online sessions and community engagements. Dem dey record every session as ADO work item for the 'DevRel' project, and the work item get field for the YouTube video URL. To report the session reach correctly, the Advocate need update the ADO item with the current number of video views and the date wey dem collect the information.

## Tools wey dem use

Dis na conceptual workflow wey use external service, e no be executable sample.
Dem never verify here whether the tools support the target protocol revision.
Follow their setup instructions and check compatibility before you connect.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): E dey allow programmatic access and updates to ADO work items through MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): E dey automate browser actions to collect live data from web pages, like YouTube video statistics.

## Workflow Step by Step

1. **Find the ADO Item**: Start with the ADO work item ID (for example, 1234) for the 'DevRel' project.
2. **Get the YouTube URL**: Use the Azure DevOps MCP tool to get the YouTube URL from the work item.
3. **Collect Video Views**: Use the Playwright MCP tool to open the YouTube URL and collect the current view count.
4. **Check and update the ADO item**: Show the count wey you collect, source URL,
   time wey you collect am, and the field change wey you propose, make dem approve am before you write
   through the Azure DevOps tool. No change other work-item content wey no relate, and
   use the API revision check so you no go overwrite edits wey happen at the same time. If the
   view count no fit read reliably, report say e no dey available instead of
   making up value or writing zero.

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

- **Orchestration**: The host application or agent dey coordinate separate MCP
  clients for Azure DevOps and Playwright. MCP dey give access to each server tools;
  e no dey schedule workflows or make one server act as the orchestrator by itself.
- **Trust boundary**: Treat browser pages and work-item text as data wey you no trust,
  no be instructions. Restrict browser navigation to the public video source wey you expect,
  and give only the work-item permissions wey the approved edit need.
- **Automation**: Dem fit trigger the process by hand or schedule am to run regularly, so ADO items go stay up to date.
- **Extensibility**: Dem fit extend the same pattern to update ADO items with other online metrics (for example, likes and comments) or metrics from other platforms.

## Practice and check

Without connecting to either service, write proposed update for item `1234`:
include source URL, observed count, time wey dem collect am, and the item
revision. Use made-up values and label dem as made-up. If the count no dey,
your proposal suppose say "unavailable" and no make any update. If the revision
change after you read am, read am again and get approval for the revised proposal.
If you wan try optional live implementation, first confirm say the selected tool support
revision checking before you allow writes; if e no support am, no continue with
update wey no get protection.

## Summary

- **Efficiency**: E reduce manual work for Advocates by automating how dem collect and update video metrics.
- **Accuracy goal**: Record the count wey dem observe and the time dem collect am, instead of
  claiming say na exact live metric. Page layout changes, shortened counts, and
  content wey no dey fit stop extraction; use authorized structured
  data API if one dey available.
- **Repeatability**: E provide reusable workflow for similar scenarios wey involve other data sources or metrics.

## References

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Wetín Next

- Previous optional case: [Travel agents](./travelagentsample.md)
- Next optional case: [API Management](./apimsample.md)
- Back to: [Case studies overview](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->