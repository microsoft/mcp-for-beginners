// Talks to the local hosted agent and asks a person before any approval-gated tool runs.
//
// Usage (with HostedAgent running on http://localhost:8088):
//   dotnet run --project Caller -- "What's the weather in Seattle?"
//
// Don't add "store": false to these requests. Approval state is kept only for stored
// responses, so the follow-up approval can't resume an unstored response.

using System.Net.Http.Json;
using System.Text.Json.Nodes;
using ToolboxCaller;

const int MaxApprovalRounds = 5;

if (args.Length == 0)
{
    Console.Error.WriteLine("Usage: dotnet run --project Caller -- \"<your question>\"");
    return 2;
}

string url = Environment.GetEnvironmentVariable("AGENT_URL") ?? "http://localhost:8088/responses";
bool interactive = !Console.IsInputRedirected;
using var http = new HttpClient { Timeout = TimeSpan.FromMinutes(5) };

JsonObject response = await PostAsync(new JsonObject { ["input"] = string.Join(' ', args) });

for (int round = 0; round < MaxApprovalRounds; round++)
{
    PrintText(response);
    var pending = ApprovalGate.FindApprovalRequests(response["output"] as JsonArray);
    if (pending.Count == 0)
    {
        return 0;
    }

    var answers = new JsonArray();
    foreach (string requestId in pending.Keys)
    {
        bool approve = ApprovalGate.Decide(pending, requestId, prompt =>
        {
            Console.Write(prompt);
            return Console.ReadLine();
        }, interactive, Console.WriteLine);
        answers.Add(ApprovalGate.ApprovalResponse(requestId, approve));
    }

    response = await PostAsync(new JsonObject
    {
        ["input"] = answers,
        ["previous_response_id"] = response["id"]?.GetValue<string>(),
    });
}

PrintText(response);
Console.Error.WriteLine($"Stopped after {MaxApprovalRounds} approval rounds.");
return 1;

async Task<JsonObject> PostAsync(JsonObject body)
{
    HttpResponseMessage reply;
    try
    {
        reply = await http.PostAsJsonAsync(url, body);
    }
    catch (HttpRequestException error)
    {
        throw new InvalidOperationException($"Couldn't reach the agent at {url}: {error.Message}. Is HostedAgent running?");
    }

    string text = await reply.Content.ReadAsStringAsync();
    if (!reply.IsSuccessStatusCode)
    {
        throw new InvalidOperationException($"Agent returned HTTP {(int)reply.StatusCode}: {text}");
    }

    return JsonNode.Parse(text) as JsonObject ?? throw new InvalidOperationException("Agent returned non-JSON output.");
}

static void PrintText(JsonObject response)
{
    foreach (JsonNode? node in response["output"] as JsonArray ?? [])
    {
        if (node is not JsonObject item || item["type"]?.GetValue<string>() != "message")
        {
            continue;
        }

        foreach (JsonNode? part in item["content"] as JsonArray ?? [])
        {
            if (part is JsonObject content && content["type"]?.GetValue<string>() == "output_text")
            {
                Console.WriteLine($"Agent: {content["text"]?.GetValue<string>()}");
            }
        }
    }
}
