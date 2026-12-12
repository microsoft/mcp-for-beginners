using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

namespace Calculator.Tools;

/// <summary>
/// Sample MCP Calculator Server implementation in C#.
/// 
/// This class demonstrates how to create a simple MCP server with calculator tools
/// that can perform basic arithmetic operations (add, subtract, multiply, divide).
/// </summary>
[McpServerToolType]
public class CalculatorTool
{
    [McpServerTool, Description("Calculates the sum of two numbers")]
    public double Add(double numberA, double numberB)
    {
        return numberA + numberB;
    }

    [McpServerTool, Description("Calculates the difference of two numbers")]
    public double Subtract(double numberA, double numberB)
    {
        return numberA - numberB;
    }

    [McpServerTool, Description("Calculates the product of two numbers")]
    public double Multiply(double numberA, double numberB)
    {
        return numberA * numberB;
    }
    
    [McpServerTool, Description("Calculates the quotient of two numbers")]
    public double Divide(double numberA, double numberB)
    {
        if (numberB == 0)
        {
            // The SDK only passes McpException messages on to the client;
            // other exceptions become a generic "An error occurred" result
            throw new McpException("Cannot divide by zero");
        }
        return numberA / numberB;
    }

    [McpServerTool, Description("Finds the next 5 prime numbers after the given number (at most 1,000,000)")]
    public List<long> NextFivePrimeNumbers(long startNumber, CancellationToken cancellationToken = default)
    {
        cancellationToken.ThrowIfCancellationRequested();
        if (startNumber > 1_000_000)
        {
            throw new McpException("Starting number must be at most 1,000,000");
        }

        var result = new List<long>(5);
        long number = Math.Max(startNumber, 1);
        
        for (var candidates = 0; candidates < 1_000; candidates++)
        {
            cancellationToken.ThrowIfCancellationRequested();
            number++;
            if (IsPrime(number))
            {
                result.Add(number);
                if (result.Count == 5)
                {
                    return result;
                }
            }
        }
        
        throw new McpException("Could not find five primes within the search limit");
    }
    
    // Helper method to efficiently check if a number is prime
    private static bool IsPrime(long number)
    {
        if (number <= 1) return false;
        if (number <= 3) return true;
        if (number % 2 == 0 || number % 3 == 0) return false;
        
        // Check divisibility using the 6k±1 optimization
        for (long i = 5; i <= number / i; i += 6)
        {
            if (number % i == 0 || number % (i + 2) == 0)
            {
                return false;
            }
        }
        
        return true;
    }
}