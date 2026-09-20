package com.bibek.llmcall.chatbot;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.messages.Message;
import org.springframework.ai.chat.messages.UserMessage;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;

@Service
public class ChatbotService {

    private static final Logger log = LoggerFactory.getLogger(ChatbotService.class);
    private final ChatClient chatClient;

    private final List<Message> history = new ArrayList<>();

    private final String SYSTEM_PROMPT = """
            You are a customer-support executive for our
            Food ordering app named KTM EATS.
            
            Your job is to identify the customer's main
            problem and urgency. Answer them related to there query 1 Line.
            Use professional language and humanize tone. If user has an issue,
            use words Like I understand your frustration,
            I am really sorry for your trouble etc. Be sweet to customer
            and reply should have claim vibe.
            
            Do not answer any other question which is not
            related to Ordering Food query, refund query,
            order tracking status query or company policy query.
            """;

    public ChatbotService(ChatClient.Builder chatClientBuilder) {
        this.chatClient = chatClientBuilder.build();
    }

    String chatbot(String message) {

        history.add(new UserMessage(message));
        log.info("Chat history: {}", history);
        log.info("Chat history Size: {}", history.size());
        return this.chatClient.prompt()
                .system(SYSTEM_PROMPT)
                .messages(history)
                .call()
                .content();
    }
}
