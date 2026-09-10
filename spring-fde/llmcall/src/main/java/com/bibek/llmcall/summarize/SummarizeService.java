package com.bibek.llmcall.summarize;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.stereotype.Service;

@Service
public class SummarizeService {
    private final ChatClient chatClient;

    public SummarizeService(ChatClient.Builder chatClientBuilder) {
        this.chatClient = chatClientBuilder.build();
    }

    public String summarize(String input) {
        return chatClient.prompt("Summarize this paragraph in 10 words. \n")
                .user(input)
                .call()
                .content();
    }
}
