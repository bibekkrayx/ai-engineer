package com.bibek.llmcall.aiagentintro;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/agent")
public class AiagentController {

    private final AiagentService aiagentService;
    public AiagentController(AiagentService aiagentService) {
        this.aiagentService = aiagentService;
    }

    @PostMapping("/calc")
    public String calc(@RequestBody String input) {
        return  aiagentService.agent(input);
    }
}
