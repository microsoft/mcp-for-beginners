package com.microsoft.cognitiveservices.service;

import org.springframework.stereotype.Service;

import com.microsoft.cognitiveservices.Bot;
import com.microsoft.cognitiveservices.ContentSafetyUtil;
import com.microsoft.cognitiveservices.LangChain4jClient;

import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import jakarta.annotation.PreDestroy;

@Service
public class ContentSafetyService {

    private final ChatModel model;
    private final McpClient mcpClient;
    private final Bot bot;

    public ContentSafetyService() {
        this(createModel(), LangChain4jClient.createMcpClient("http://127.0.0.1:8080/mcp"));
    }

    ContentSafetyService(ChatModel model, McpClient mcpClient) {
        this.model = model;
        this.mcpClient = mcpClient;
        ToolProvider toolProvider = McpToolProvider.builder()
                .mcpClients(List.of(mcpClient))
                .build();
        this.bot = AiServices.builder(Bot.class)
                .chatModel(model)
                .toolProvider(toolProvider)
                .build();
    }

    private static ChatModel createModel() {
        String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
        return OpenAiOfficialChatModel.builder()
            .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
            .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
            .isMicrosoftFoundry(true)
            .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
                .timeout(Duration.ofMinutes(60))
                .build();

    }

    @PreDestroy
    public void cleanup() {
        try {
            if (mcpClient != null) {
                mcpClient.close();
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    /**
     * Process a user prompt through content safety check and bot
     * 
     * @param prompt The user's prompt
     * @return A map containing the safety check result and bot response (if safe)
     */
    public Map<String, String> processPrompt(String prompt) {
        Map<String, String> result = new HashMap<>();
        
        // Check content safety
        String safetyResult = ContentSafetyUtil.checkContentIsSafe(prompt);
        result.put("safetyResult", safetyResult);
        
        // Only process with the bot if content is safe
        if (safetyResult.contains("RESULT: Content is safe.")) {
            try {
                String botResponse = bot.chat(prompt);
                
                // Also check the bot's response for safety
                String botResponseSafetyResult = ContentSafetyUtil.checkContentIsSafe(botResponse);
                result.put("botResponseSafetyResult", botResponseSafetyResult);
                
                if (botResponseSafetyResult.contains("RESULT: Content is safe.")) {
                    result.put("botResponse", botResponse);
                    result.put("isSafe", "true");
                } else {
                    result.put("botResponse", "The generated response was flagged for safety concerns and cannot be displayed.");
                    result.put("isSafe", "false");
                }
            } catch (Exception e) {
                result.put("error", "Error processing prompt: " + e.getMessage());
                result.put("isSafe", "true"); // Content was safe, but processing failed
            }
        } else {
            result.put("isSafe", "false");
        }
        
        return result;
    }
}