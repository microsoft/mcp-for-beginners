package com.example.mcp;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Component;

@Component
public class HelloController {

    @Tool(description = "Return a greeting from the OAuth-protected MCP server")
    public String hello() {
        return "Hello from MCP OAuth2 Demo!";
    }
}
