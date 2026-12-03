// Caller-side approval gate for MCP tool calls made by a hosted agent.
//
// A toolbox tool configured with require_approval: always is only metadata. The toolbox
// MCP endpoint does not block tools/call. The hosted agent pauses and emits an
// mcp_approval_request item, and this code is what actually asks a person first.
//
// The gate is deliberately strict: anything it can't show clearly to a person is denied.

using System.Text.Json;
using System.Text.Json.Nodes;

namespace ToolboxCaller;

public sealed record ApprovalRequest(string Id, string Name, string Arguments, string ServerLabel);

public static class ApprovalGate
{
    public const string RequestType = "mcp_approval_request";
    public const string ResponseType = "mcp_approval_response";
    public const string Prompt = "Approve this MCP tool call? (y/N): ";

    /// <summary>Returns pending approval requests from a Responses output array. Other items are ignored.</summary>
    public static Dictionary<string, ApprovalRequest> FindApprovalRequests(JsonArray? output)
    {
        var pending = new Dictionary<string, ApprovalRequest>(StringComparer.Ordinal);
        foreach (JsonNode? node in output ?? [])
        {
            if (node is not JsonObject item || Text(item, "type") != RequestType)
            {
                continue;
            }

            string id = Text(item, "id");
            if (id.Length == 0)
            {
                continue;
            }

            pending[id] = new ApprovalRequest(id, Text(item, "name"), Text(item, "arguments"), Text(item, "server_label"));
        }

        return pending;
    }

    /// <summary>
    /// Asks a person whether to approve one request. Returns true only on an explicit yes.
    /// Denies without asking when the id is unknown, the tool name is missing, the arguments
    /// aren't a JSON object, or there's no interactive user.
    /// </summary>
    public static bool Decide(
        IReadOnlyDictionary<string, ApprovalRequest> pending,
        string requestId,
        Func<string, string?> ask,
        bool interactive,
        Action<string> show)
    {
        if (!pending.TryGetValue(requestId, out ApprovalRequest? request))
        {
            show($"Denied: unknown approval request '{requestId}'.");
            return false;
        }

        if (request.Name.Length == 0)
        {
            show($"Denied: approval request '{requestId}' has no tool name.");
            return false;
        }

        JsonObject? arguments = ParseArguments(request.Arguments);
        if (arguments is null)
        {
            show($"Denied: approval request '{requestId}' has arguments that aren't a JSON object.");
            return false;
        }

        if (!interactive)
        {
            show($"Denied: no interactive user to approve '{request.Name}'.");
            return false;
        }

        string server = request.ServerLabel.Length > 0 ? $" (server: {request.ServerLabel})" : "";
        string shown = arguments.ToJsonString(new JsonSerializerOptions { WriteIndented = true });
        show($"The agent wants to call tool '{request.Name}'{server} with arguments:\n{shown}");

        string answer = (ask(Prompt) ?? "").Trim().ToLowerInvariant();
        bool approved = answer is "y" or "yes";
        show(approved ? "Approved." : "Denied.");
        return approved;
    }

    /// <summary>Builds the mcp_approval_response input item that resumes the agent.</summary>
    public static JsonObject ApprovalResponse(string requestId, bool approve) => new()
    {
        ["type"] = ResponseType,
        ["approval_request_id"] = requestId,
        ["approve"] = approve,
    };

    private static JsonObject? ParseArguments(string raw)
    {
        if (raw.Length == 0)
        {
            return [];
        }

        try
        {
            return JsonNode.Parse(raw) as JsonObject;
        }
        catch (JsonException)
        {
            return null;
        }
    }

    private static string Text(JsonObject item, string key) =>
        item[key] is JsonValue value && value.TryGetValue(out string? text) ? text : "";
}
