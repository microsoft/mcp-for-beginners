using Calculator.Tools;

var builder = WebApplication.CreateBuilder(args);       
builder.Configuration["AllowedHosts"] ??= "localhost;127.0.0.1;[::1]";
if (string.IsNullOrEmpty(builder.Configuration["urls"]))
{
    builder.WebHost.UseUrls("http://127.0.0.1:5058");
}
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
	   .AddMcpServer()
	   .WithHttpTransport(o => o.Stateless = true)
	   .WithTools<CalculatorTool>();

builder.AddServiceDefaults();

var app = builder.Build();

app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});

app.MapDefaultEndpoints();

app.MapMcp("/mcp");

app.Run();