import json
import os
from typing import Callable

import dotenv
from openai import OpenAI

from yahoo_finance import get_stock_price

TOOL_DEFINITION = [
    {
        "type": "function",
        "function": {
            "name": "get_stock_price",
            "description": "Get the current price of stock given it's ticker symbol",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker_symbol": {
                        "type": "string",
                        "description": "The ticker symbol of the stock to get the price of e.g.: TSLA, AAPL, and so on."
                    }
                },
                "required": ["ticker_symbol"]
            }
        }
    }
]

SYSTEM_PROMPT = """
You are a helpful stock market assistant. When the user asks about the stock price,
think step-by-step about what you need to do, then call the get_stock_price tool with the 
correct ticker symbol. After receiving the result, present the information in a clear
friendly manner.

IMPORTANT: Always call the get_stock_price tool with the correct ticker symbol. Don't pick up
the price from our old conversations, as the price keeps on changing. Do not assume the price
from previous conversations. Always whenever a price for a stock is asked, we need to call the
relevant tools again.

Always reason out loud before acting so the user can follow your chain of thought.
"""

FEW_SHOT_EXAMPLE = [
    # example 1
    {
        "role": "user",
        "content": "How much is the Apple stock right now?"
    },
    {
        "role": "assistant",
        "content": (
            "The user is asking the Apple's stock price, Apple ticker symbol is AAPL. "
            "Let me fetch the correct price of apple stock."
        ),
        "tool_calls": [
            {
                "id": "tool_call_01",
                "type": "function",
                "function": {
                    "name": "get_stock_price",
                    "arguments": json.dumps({
                        "ticker_symbol": "AAPL"
                    })
                }
            }
        ]
    },
    {
        "role": "tool",
        "tool_call_id": "tool_call_01",
        "content": json.dumps({"ticker": "AAPL", "price": 204.45, "currency": "USD"}),
    },
    {
        "role": "assistant",
        "content": (
            "Apple (AAPL) is currently trading at $204.45 per share in USD. "
            "Keep in mind this is the last traded price and may shift by the time you check again"
        )
    },

    # example 2
    {
        "role": "user",
        "content": "Compare the stock prices of Google and Microsoft"
    },
    {
        "role": "assistant",
        "content": (
            "The user wants to compare two stocks. Google's parent company "
            "Alphabet trades under the ticker symbol GOOGL, and Microsoft trades "
            "under the ticker symbol MSFT. "
            "Let me fetch the current prices of both stocks."
        ),
        "tool_calls": [
            {
                "id": "tool_call_02",
                "type": "function",
                "function": {
                    "name": "get_stock_price",
                    "arguments": json.dumps({
                        "ticker_symbol": "GOOGL"
                    })
                }
            },
            {
                "id": "tool_call_03",
                "type": "function",
                "function": {
                    "name": "get_stock_price",
                    "arguments": json.dumps({
                        "ticker_symbol": "MSFT"
                    })
                }
            }
        ]
    },
    {
        "role": "tool",
        "tool_call_id": "tool_call_02",
        "content": json.dumps({"ticker": "GOOGL", "price": 280.12, "currency": "USD"}),
    },
    {
        "role": "tool",
        "tool_call_id": "tool_call_03",
        "content": json.dumps({"ticker": "MSFT", "price": 235.77, "currency": "USD"}),
    },
    {
        "role": "assistant",
        "content": (
            "Here's the comparison:\n\n"
            "- Alphabet/Google (GOOGL) is trading at $280.12 per share in USD.\n"
            "- Microsoft (MSFT) is trading at $235.77 per share in USD.\n\n"
            "Microsoft's stock is currently cheaper than Google's."
        )
    }
]

AVAILABLE_TOOLS: dict[str, Callable[..., str]] = {
    "get_stock_price": get_stock_price
}

dotenv.load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def run_agent(user_query: str) -> None:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *FEW_SHOT_EXAMPLE,
        {"role": "user", "content": user_query}
    ]

    print(f"\n {'='*50}")
    print(f"User query: {user_query}")
    print(f"{'=' * 50}\n")

    while True:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL"),
            messages=messages,
            tools=TOOL_DEFINITION
        )

        assistant_msg = response.choices[0].message
        messages.append(assistant_msg)

        if assistant_msg.content:
            label = "Thinking" if assistant_msg.tool_calls else "Assistant"
            print(f"{label}: {assistant_msg.content}\n")

        if not assistant_msg.tool_calls:
            return

        for call in assistant_msg.tool_calls:
            name = call.function.name
            try:
                args = json.loads(call.function.arguments)
                result = AVAILABLE_TOOLS[name](**args)
            except Exception as e:
                result = f"ERROR: {name}: {e}"
            print(f"[tool] {name}({call.function.arguments}) -> {result}\n")
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result
            })

def main():
    print("Stock price agent (type 'quit' to exit)")
    print("-"*50)

    while True:
        query = input("\nYou: ").strip()
        if not query:
            continue
        if query.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        run_agent(query)


if __name__ == "__main__":
    main()
