// Offline smoke tests for the caller-side approval gate. No Azure access needed.

using System.Text.Json.Nodes;
using ToolboxCaller;

var failures = new List<string>();

void Check(bool condition, string name)
{
    Console.WriteLine($"{(condition ? "PASS" : "FAIL")} {name}");
    if (!condition)
    {
        failures.Add(name);
    }
}

static JsonObject Request(string? name = "send_email", string arguments = "{\"to\": \"ada@example.com\"}") => new()
{
    ["type"] = "mcp_approval_request",
    ["id"] = "mcpr_123",
    ["name"] = name,
    ["arguments"] = arguments,
    ["server_label"] = "mail",
};

static Dictionary<string, ApprovalRequest> Pending(JsonObject request) =>
    ApprovalGate.FindApprovalRequests([request]);

static string NeverAsk(string prompt) => throw new InvalidOperationException("The gate must not ask in this case.");

static void Quiet(string message)
{
}

var shown = new List<string>();
var prompts = new List<string>();
bool approved = ApprovalGate.Decide(Pending(Request()), "mcpr_123", prompt =>
{
    prompts.Add(prompt);
    return " Y ";
}, interactive: true, shown.Add);
Check(approved && prompts.SequenceEqual([ApprovalGate.Prompt]), "approves only on explicit yes");
Check(shown.Count > 0 && shown[0].Contains("send_email") && shown[0].Contains("ada@example.com"), "shows tool name and arguments");

bool anyApproved = new[] { "", "n", "no", "maybe", "yes please" }
    .Any(answer => ApprovalGate.Decide(Pending(Request()), "mcpr_123", _ => answer, interactive: true, Quiet));
Check(!anyApproved, "denies any other answer");

Check(!ApprovalGate.Decide(Pending(Request()), "mcpr_123", _ => null, interactive: true, Quiet), "denies when input ends");
Check(!ApprovalGate.Decide(Pending(Request()), "mcpr_123", NeverAsk, interactive: false, Quiet), "denies when not interactive");
Check(!ApprovalGate.Decide(Pending(Request()), "mcpr_other", NeverAsk, interactive: true, Quiet), "denies unknown request id");
Check(
    !ApprovalGate.Decide(Pending(Request(arguments: "not json")), "mcpr_123", NeverAsk, interactive: true, Quiet)
    && !ApprovalGate.Decide(Pending(Request(arguments: "[1, 2]")), "mcpr_123", NeverAsk, interactive: true, Quiet)
    && !ApprovalGate.Decide(Pending(Request(name: null)), "mcpr_123", NeverAsk, interactive: true, Quiet),
    "denies malformed requests");

JsonObject payload = ApprovalGate.ApprovalResponse("mcpr_123", true);
Check(
    payload["type"]?.GetValue<string>() == "mcp_approval_response"
    && payload["approval_request_id"]?.GetValue<string>() == "mcpr_123"
    && payload["approve"]?.GetValue<bool>() == true
    && payload.Count == 3,
    "builds approval response payload");

var output = new JsonArray
{
    new JsonObject { ["type"] = "message", ["content"] = new JsonArray() },
    new JsonObject { ["type"] = "mcp_call", ["id"] = "mcp_1", ["name"] = "search" },
    new JsonObject { ["type"] = "mcp_approval_request", ["name"] = "no_id" },
    JsonValue.Create("not an object"),
    Request(),
};
Check(ApprovalGate.FindApprovalRequests(output).Keys.SequenceEqual(["mcpr_123"]), "ignores non-approval items");

Console.WriteLine(failures.Count == 0 ? "All approval gate checks passed." : $"{failures.Count} check(s) failed.");
return failures.Count == 0 ? 0 : 1;
