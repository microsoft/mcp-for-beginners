package com.microsoft.mcp.sample.client;

import java.util.Map;

import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;

public class SDKClient {
	
	public static void main(String[] args) {
		var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
		new SDKClient(transport).run();
	}
	
	private final McpClientTransport transport;

	public SDKClient(McpClientTransport transport) {
		this.transport = transport;
	}

	public void run() {

		var client = McpClient.sync(this.transport).build();
		System.out.println("Server = " + client.discover());

		// List and demonstrate tools
		ListToolsResult toolsList = client.tools().list();
		System.out.println("Available Tools = " + toolsList);

		CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
		System.out.println("Add Result = " + resultAdd);

		CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
		System.out.println("Subtract Result = " + resultSubtract);

		CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
		System.out.println("Multiply Result = " + resultMultiply);

		CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
		System.out.println("Divide Result = " + resultDivide);

		CallToolResult resultPower = client.tool("power").arguments(Map.of("base", 2.0, "exponent", 8.0)).call();
		System.out.println("Power Result = " + resultPower);

		CallToolResult resultSqrt = client.tool("squareRoot").arguments(Map.of("number", 16.0)).call();
		System.out.println("Square Root Result = " + resultSqrt);

		CallToolResult resultAbsolute = client.tool("absolute").arguments(Map.of("number", -5.5)).call();
		System.out.println("Absolute Result = " + resultAbsolute);

		CallToolResult resultModulus = client.tool("modulus").arguments(Map.of("a", 10.0, "b", 3.0)).call();
		System.out.println("Modulus Result = " + resultModulus);

		CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
		System.out.println("Help = " + resultHelp);

	}
}
