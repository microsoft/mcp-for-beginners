package com.example.mcp;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.ServerHttpHeaderValidator;

@SpringBootApplication
public class Application {

    public static void main(String[] args) {
        SpringApplication.run(Application.class, args);
    }

    @Bean
    public ToolCallbackProvider greetingTools(HelloController greeting) {
        return MethodToolCallbackProvider.builder().toolObjects(greeting).build();
    }

    @Bean
    public ServerHttpHeaderValidator httpHeaderValidator() {
        return DefaultServerTransportSecurityValidator.builder()
                .allowedHost("127.0.0.1:*").allowedHost("localhost:*")
                .allowedOrigin("http://127.0.0.1:*").allowedOrigin("http://localhost:*")
                .build();
    }
}
