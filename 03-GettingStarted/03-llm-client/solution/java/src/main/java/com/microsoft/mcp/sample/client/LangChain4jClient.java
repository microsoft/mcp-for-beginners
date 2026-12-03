package com.microsoft.mcp.sample.client;

import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;
import dev.langchain4j.service.tool.ToolProviderRequest;
import dev.langchain4j.service.tool.ToolProviderResult;
import dev.langchain4j.service.tool.ToolExecutor;
import dev.langchain4j.service.tool.ToolExecutionResult;
import dev.langchain4j.invocation.InvocationContext;
import dev.langchain4j.agent.tool.ToolExecutionRequest;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.io.Console;
import java.time.Duration;
import java.util.Map;
import java.util.List;
import java.util.function.Predicate;

public class LangChain4jClient {

        private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
        private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
        private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
                        "global_en", "https://api.minimax.io/v1",
                        "cn_zh", "https://api.minimaxi.com/v1");

        public static void main(String[] args) throws Exception {

                ChatModel model = createModel(System.getenv());

                McpClient mcpClient = createMcpClient("http://127.0.0.1:8080/mcp");

                ToolProvider toolProvider = requireApproval(McpToolProvider.builder()
                                .mcpClients(List.of(mcpClient))
                                .build(), LangChain4jClient::confirmTool);

                Bot bot = AiServices.builder(Bot.class)
                                .chatModel(model)
                                .toolProvider(toolProvider)
                                .build();
                try {
                        String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
                        System.out.println(response);

                        response = bot.chat("What's the square root of 144?");
                        System.out.println(response);

                        response = bot.chat("Show me the help for the calculator service");
                        System.out.println(response);
                } finally {
                        mcpClient.close();
                }
        }

        static ToolProvider requireApproval(ToolProvider delegate, Predicate<ToolExecutionRequest> approve) {
                return new ToolProvider() {
                        @Override
                        public ToolProviderResult provideTools(ToolProviderRequest request) {
                                var tools = delegate.provideTools(request).aiServiceTools().stream().map(tool -> {
                                        ToolExecutor executor = tool.toolExecutor();
                                        ToolExecutor guarded = new ToolExecutor() {
                                                private void check(ToolExecutionRequest call) {
                                                        if (!approve.test(call))
                                                                throw new IllegalStateException("Tool call was not approved");
                                                }

                                                @Override
                                                public String execute(ToolExecutionRequest call, Object memoryId) {
                                                        check(call);
                                                        return executor.execute(call, memoryId);
                                                }

                                                @Override
                                                public ToolExecutionResult executeWithContext(ToolExecutionRequest call, InvocationContext context) {
                                                        check(call);
                                                        return executor.executeWithContext(call, context);
                                                }
                                        };
                                        return tool.toBuilder().toolExecutor(guarded).build();
                                }).toList();
                                return new ToolProviderResult(tools);
                        }

                        @Override
                        public boolean isDynamic() {
                                return delegate.isDynamic();
                        }
                };
        }

        static boolean confirmTool(ToolExecutionRequest call) {
                Console console = System.console();
                if (console == null) return false;
                try {
                        var details = new ObjectMapper().writeValueAsString(
                                        Map.of("tool", call.name(), "arguments", call.arguments()));
                        String answer = console.readLine("Approve tool call %s? [y/N] ", details);
                        return answer != null && answer.trim().equalsIgnoreCase("y");
                } catch (JsonProcessingException e) {
                        throw new IllegalStateException("Cannot display tool call for approval", e);
                }
        }

        static McpClient createMcpClient(String endpoint) {
                McpTransport transport = StreamableHttpMcpTransport.builder()
                                .url(endpoint)
                                .timeout(Duration.ofSeconds(60))
                                .build();
                return new DefaultMcpClient.Builder()
                                .protocolVersion("2026-07-28")
                                .subscribeToToolListChanges(false)
                                .transport(transport)
                                .build();
        }

        static ChatModel createModel(Map<String, String> environment) {
                return OpenAiOfficialChatModel.builder()
                                .baseUrl(resolveBaseUrl(environment))
                                .apiKey(requireEnv(environment, "OPENAI_API_KEY"))
                                .timeout(Duration.ofSeconds(60))
                                .modelName(resolveModelName(environment))
                                .build();
        }

        static String resolveBaseUrl(Map<String, String> environment) {
                String baseUrl = environment.get("OPENAI_BASE_URL");
                if (baseUrl != null && !baseUrl.isBlank()) {
                        return baseUrl;
                }

                String region = environment.get("MINIMAX_REGION");
                if (region == null || region.isBlank()) {
                        return DEFAULT_BASE_URL;
                }

                String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
                if (regionalBaseUrl == null) {
                        throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region);
                }
                return regionalBaseUrl;
        }

        private static String resolveModelName(Map<String, String> environment) {
                String modelId = environment.get("MINIMAX_MODEL_ID");
                if (modelId == null || modelId.isBlank()) {
                        return DEFAULT_MODEL_ID;
                }
                // Preserve explicit legacy and custom model IDs.
                return modelId;
        }

        private static String requireEnv(Map<String, String> environment, String name) {
                String value = environment.get(name);
                if (value == null || value.isBlank()) {
                        throw new IllegalStateException(name + " environment variable is not set");
                }
                return value;
        }
}
