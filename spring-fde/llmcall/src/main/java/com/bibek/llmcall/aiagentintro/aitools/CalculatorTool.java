package com.bibek.llmcall.aiagentintro.aitools;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.ai.tool.annotation.Tool;
import org.springframework.ai.tool.annotation.ToolParam;
import org.springframework.stereotype.Component;

@Component
public class CalculatorTool {
    private static final Logger log = LoggerFactory.getLogger(CalculatorTool.class);

    @Tool(description = """
            Perform arithmetic operation on two number.
            Supported operation are: add, subtract, multiply, divide, mod and power only.
            """)
    public double calculateNumber(
            @ToolParam(description = "Operation: add, subtract, multiply, divide, mod, and power")
            String operation,
            @ToolParam(description = "First number")
            double a,
            @ToolParam(description = "Second number")
            double b) {

        log.info("===========Calculator Tool Called===========");

        switch (operation) {
            case "add" -> {
                log.info("===========Add Called===========");
                return a + b;
            }
            case "subtract" -> {
                log.info("===========Subtract Called===========");
                return a - b;
            }
            case "multiply" -> {
                log.info("===========Multiply Called===========");
                return a * b;
            }
            case "divide" -> {
                log.info("===========Divide Called===========");
                if (b == 0) {
                    throw new IllegalArgumentException("Divide by zero");
                }
                return a / b;
            }
            case "mod" -> {
                log.info("===========Mod Called===========");
                return a % b;
            }
            case "power" -> {
                log.info("===========Power Called===========");
                return Math.pow(a, b);
            }
            case null, default -> throw new IllegalArgumentException("Unsupported operation");
        }
    }
}