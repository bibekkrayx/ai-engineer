package com.bibek.llmcall.summarize;

import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
public class SummarizeController {

    private final SummarizeService summarizeService;

    public SummarizeController(SummarizeService summarizeService) {
        this.summarizeService = summarizeService;
    }

    @PostMapping("/summarize")
    public String summarize(@RequestBody String input) {
        return summarizeService.summarize(input);
    }

    @GetMapping("/test-api")
    public String testApi() {
        return "test api";
    }
}


