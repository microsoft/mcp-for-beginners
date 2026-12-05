using MigrationLab;

// Each check starts a frozen Python peer from ../python and drives it with the real C# SDK.
// Pass --trace-dir <folder> to keep every recorded wire trace as JSON Lines.
var traceDir = args is ["--trace-dir", var folder] ? folder : null;
if (args.Length > 0 && traceDir is null)
{
    Console.Error.WriteLine("Usage: dotnet run [-- --trace-dir <folder>]");
    return 2;
}

return await SelfTest.RunAsync(traceDir);
