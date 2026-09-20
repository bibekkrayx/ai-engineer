package com.bibek.llmcall.chatbot;

import org.springframework.web.bind.annotation.*;

@RestController()
@RequestMapping("/api")
public class ChatbotController {

    private final ChatbotService chatbotService;

    public ChatbotController(ChatbotService chatbotService) {
        this.chatbotService = chatbotService;
    }

    @PostMapping("/chat")
    public String chatbot(@RequestBody String message) {
        return chatbotService.chatbot(message);
    }

    @GetMapping("/chat-test")
    public String chatbotTest() {
        return "OK";
    }
}
