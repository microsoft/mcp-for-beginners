package com.example.calculatorclient;

import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.McpSyncClient;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import java.util.Map;

@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    public static void main(String[] args) {
        SpringApplication.run(CalculatorClientApplication.class, args);
    }

    @Override
    public void run(String... args) {
        var client = McpClient.sync(HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build()).build();
        System.out.println("Server = " + client.discover());
        System.out.println(calculate(client));
    }

    static CallToolResult calculate(McpSyncClient client) {
        return client.tool("calculate")
                .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
                .progress(progress -> System.out.println(progress.message()))
                .call();
    }
}
