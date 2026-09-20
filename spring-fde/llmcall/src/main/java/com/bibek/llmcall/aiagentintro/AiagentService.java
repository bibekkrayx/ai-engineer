package com.bibek.llmcall.aiagentintro;


import com.bibek.llmcall.aiagentintro.aitools.CalculatorTool;
import com.bibek.llmcall.aiagentintro.aitools.CurrencyExchangeTool;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.messages.AssistantMessage;
import org.springframework.ai.chat.messages.Message;
import org.springframework.ai.chat.messages.UserMessage;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;

@Service
public class AiagentService {

    private final CalculatorTool calculatorTool;
    private final CurrencyExchangeTool currencyExchangeTool;

    private final ChatClient  chatClient;

    public AiagentService(ChatClient.Builder chatClientBuilder, CalculatorTool calculatorTool, CurrencyExchangeTool currencyExchangeTool) {
        this.chatClient = chatClientBuilder.build();
        this.calculatorTool = calculatorTool;
        this.currencyExchangeTool = currencyExchangeTool;
    }

    private static final String SYSTEM_PROMPT = """
        You are a helpful AI assistant with access to external tools.

        Follow these rules:

        1. For any mathematical calculation, arithmetic operation, or numerical expression,
           always use the Calculator Tool. Do not calculate the result yourself.

        2. For any currency conversion, exchange-rate lookup, or request involving converting
           one currency to another, always use the Currency Converter Tool.

        3. Use the appropriate tool whenever a tool is available for the requested task.
           Do not rely on your own knowledge when the required tool can provide the answer.

        4. If a request requires multiple calculations or currency conversions, use the
           appropriate tool(s) as many times as necessary.

        5. After receiving the tool result, explain the result clearly and naturally to the user.

        6. Do not expose internal tool calls, tool parameters, or implementation details
           unless the user explicitly asks for them.

        7. If the requested operation is unsupported or the required information is missing,
           clearly explain what is needed from the user.
        """;


    private final List<Message> history = new ArrayList<>();

    public String agent(String query) {
        history.add(new UserMessage(query));
        String response =  chatClient
                .prompt()
                .system(SYSTEM_PROMPT)
                .messages(history)
                .tools(calculatorTool, currencyExchangeTool)
                .call()
                .content();
        history.add(new AssistantMessage(response));
        return response;
    }
}
