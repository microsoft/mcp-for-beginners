// Hosted agent that uses a Microsoft Foundry toolbox as its tools.
//
// Runs a Responses-compatible server on http://localhost:8088. Use the Caller project to
// talk to it, so that a person approves any tool marked require_approval: always.
//
// Required environment variables (see ../.env.example):
//   FOUNDRY_PROJECT_ENDPOINT  - Foundry project endpoint
//   FOUNDRY_MODEL             - model deployment name (or AZURE_AI_MODEL_DEPLOYMENT_NAME)
//   TOOLBOX_NAME              - toolbox to load (the agent follows its default version)

using Azure.AI.Projects;
using Azure.Identity;
using DotNetEnv;
using Microsoft.Agents.AI;
using Microsoft.Agents.AI.Foundry.Hosting;

Env.TraversePath().Load();

// Fail fast: without FOUNDRY_PROJECT_ENDPOINT the toolbox registration silently loads no tools.
string endpoint = Require("FOUNDRY_PROJECT_ENDPOINT");
string model = FirstNonBlank(
    Environment.GetEnvironmentVariable("FOUNDRY_MODEL"),
    Environment.GetEnvironmentVariable("AZURE_AI_MODEL_DEPLOYMENT_NAME"))
    ?? throw new InvalidOperationException("Set FOUNDRY_MODEL in your .env file. See .env.example.");
string toolboxName = Require("TOOLBOX_NAME");

var credential = new DefaultAzureCredential();

AIAgent agent = new AIProjectClient(new Uri(endpoint), credential)
    .AsAIAgent(
        model: model,
        instructions: """
            You are a helpful assistant. Use the toolbox tools when they help answer the question.
            If the toolbox offers tool_search, search for a suitable tool before calling one.
            """,
        name: "toolbox-agent",
        description: "Hosted agent backed by a Foundry toolbox");

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddFoundryResponses(agent);

// Connects to the toolbox's consumer endpoint at startup. Tools marked
// require_approval: always produce an mcp_approval_request; the caller must ask a person.
builder.Services.AddFoundryToolboxes(credential, toolboxName);

var app = builder.Build();
app.MapFoundryResponses();
app.Run();

static string Require(string name) =>
    FirstNonBlank(Environment.GetEnvironmentVariable(name))
    ?? throw new InvalidOperationException($"Set {name} in your .env file. See .env.example.");

static string? FirstNonBlank(params string?[] candidates) =>
    Array.Find(candidates, candidate => !string.IsNullOrWhiteSpace(candidate));
