package com.microsoft.mcp.sample.server.config;

import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.ServerHttpHeaderValidator;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class TransportSecurityConfig {

    @Bean
    public ServerHttpHeaderValidator httpHeaderValidator() {
        return DefaultServerTransportSecurityValidator.builder()
                .allowedHost("127.0.0.1:*")
                .allowedHost("localhost:*")
                .allowedOrigin("http://127.0.0.1:*")
                .allowedOrigin("http://localhost:*")
                .build();
    }
}
