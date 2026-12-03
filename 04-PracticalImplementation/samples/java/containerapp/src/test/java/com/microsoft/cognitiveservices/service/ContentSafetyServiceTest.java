package com.microsoft.cognitiveservices.service;

import com.microsoft.cognitiveservices.ContentSafetyUtil;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class ContentSafetyServiceTest {

    @Test
    void screensInputAndOutputWithoutCallingAzure() {
        var model = mock(ChatModel.class);
        var mcp = mock(McpClient.class);
        when(mcp.listTools()).thenReturn(List.of());
        when(model.chat(any(ChatRequest.class))).thenReturn(
                ChatResponse.builder().aiMessage(AiMessage.from("42")).build());
        var service = new ContentSafetyService(model, mcp);
        try (var safety = mockStatic(ContentSafetyUtil.class)) {
            safety.when(() -> ContentSafetyUtil.checkContentIsSafe("Calculate")).thenReturn("RESULT: Content is safe.");
            safety.when(() -> ContentSafetyUtil.checkContentIsSafe("42")).thenReturn("RESULT: Content is safe.");
            var result = service.processPrompt("Calculate");
            assertEquals("true", result.get("isSafe"));
            assertEquals("42", result.get("botResponse"));
            safety.verify(() -> ContentSafetyUtil.checkContentIsSafe("Calculate"));
            safety.verify(() -> ContentSafetyUtil.checkContentIsSafe("42"));
        }
    }

    @Test
    void flaggedInputDoesNotReachTheModel() {
        var model = mock(ChatModel.class);
        var service = new ContentSafetyService(model, mock(McpClient.class));
        clearInvocations(model);
        try (var safety = mockStatic(ContentSafetyUtil.class)) {
            safety.when(() -> ContentSafetyUtil.checkContentIsSafe("flagged input")).thenReturn("Content flagged.");
            var result = service.processPrompt("flagged input");
            assertEquals("false", result.get("isSafe"));
            assertFalse(result.containsKey("botResponse"));
            verifyNoInteractions(model);
        }
    }
}
