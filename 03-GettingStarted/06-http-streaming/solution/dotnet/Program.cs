using server;

var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] ??= "localhost;127.0.0.1;[::1]";
if (string.IsNullOrEmpty(builder.Configuration["urls"]))
{
    builder.WebHost.UseUrls("http://127.0.0.1:3001");
}

builder.Services
       .AddMcpServer()
       .WithHttpTransport(o => o.Stateless = true)
       .WithTools<Tools>();

builder.Services.AddHttpClient();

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

app.MapMcp("/mcp");

app.Run();