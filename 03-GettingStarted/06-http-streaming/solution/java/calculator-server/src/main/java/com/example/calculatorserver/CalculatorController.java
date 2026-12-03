package com.example.calculatorserver;

import io.modelcontextprotocol.modern.server.McpSyncNotifier;
import org.springframework.ai.mcp.annotation.McpTool;
import org.springframework.stereotype.Component;

@Component
public class CalculatorController {

    @McpTool(description = "Calculate using add, sub, mul, or div, streaming progress before the result")
    public String calculate(double a, double b, String op, McpSyncNotifier notifier) {
        notifier.progress(0, 1.0, "Calculating: " + a + " " + op + " " + b);
        double result = switch (op) {
            case "add" -> a + b;
            case "sub" -> a - b;
            case "mul" -> a * b;
            case "div" -> {
                if (b == 0) {
                    throw new IllegalArgumentException("Cannot divide by zero");
                }
                yield a / b;
            }
            default -> throw new IllegalArgumentException("Unknown operation: " + op);
        };
        notifier.progress(1, 1.0, "Calculation complete");
        return Double.toString(result);
    }
}
