package com.example.calculatorserver;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.ServerHttpHeaderValidator;

@SpringBootApplication
public class CalculatorServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(CalculatorServerApplication.class, args);
    }

    @Bean
    public ServerHttpHeaderValidator httpHeaderValidator() {
        return DefaultServerTransportSecurityValidator.builder()
                .allowedHost("127.0.0.1:*").allowedHost("localhost:*")
                .allowedOrigin("http://127.0.0.1:*").allowedOrigin("http://localhost:*")
                .build();
    }
}
