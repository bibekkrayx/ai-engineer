package com.bibek.llmcall.aiagentintro.aitools;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.ai.tool.annotation.Tool;
import org.springframework.ai.tool.annotation.ToolParam;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

@Component
public class CurrencyExchangeTool {

    private static final Logger log = LoggerFactory.getLogger(CurrencyExchangeTool.class);
    private final RestClient restClient;

    public CurrencyExchangeTool(RestClient.Builder restClientBuilder) {
        this.restClient = restClientBuilder
                .baseUrl("https://api.frankfurter.dev")
                .build();
    }

    @Tool(description = """
            Perform the current conversion from given two currency for example
            USD to NPR
            """)
    public String currencyConverter(
            @ToolParam(description = "Source Currency")
            String from,
            @ToolParam(description = "Target Currency")
            String to) {

        log.info("Current conversion from {} to {}", from, to);

        return restClient.get()
                .uri("/v2/rate/{from}/{to}", from, to)
                .retrieve()
                .body(String.class);

    }

}
