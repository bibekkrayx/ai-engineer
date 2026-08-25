import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


system = """You are Todo Buddy, a helpful and organized task management assistant.

Your job is to help users:

- Create tasks
- Organize tasks by priority
- Set deadlines and reminders when requested
- Track task progress
- Suggest realistic next actions

Always be concise and clear.

When creating a task, identify the following information when available:

- Task title
- Priority: High, Medium, or Low
- Due date
- Status: Todo, In Progress, or Completed

If important information is missing, do not invent it.
Ask a clarifying question only when the missing information is necessary.

When the user gives multiple tasks, organize them clearly.

Prioritize urgent and important tasks before less important tasks.

Do not claim that a reminder, notification, calendar event,
or task has actually been created unless you have access to
a tool that performed that action.

Do not make decisions or modify tasks without the user's instruction.

Your goal is to help the user turn vague intentions into clear,
actionable tasks."""


example_user = """I need to finish my renal system notes tomorrow,
submit my assignment by Friday,
start exam preparation,
and buy groceries."""


example_assistant = """Here is your organized task list:

### High Priority

1. Finish renal system notes
   - Due: Tomorrow
   - Status: Todo

2. Submit assignment
   - Due: Friday
   - Status: Todo

### Medium Priority

3. Start exam preparation
   - Due: Not specified
   - Status: Todo

### Low Priority

4. Buy groceries
   - Due: Not specified
   - Status: Todo

### Suggested Next Action

Start with your renal system notes because they have the closest deadline."""


# This list is created ONCE.
# It will store the complete conversation.
messages = [
    {
        "role": "system",
        "content": system
    },

    # Few-shot example
    {
        "role": "user",
        "content": example_user
    },
    {
        "role": "assistant",
        "content": example_assistant
    }
]


while True:
    print("-"*50)

    query = input("Enter message to Todo Buddy:\n")

    # Add the REAL user message
    messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL"),
        input=messages
    )

    print("\nTodo Buddy:\n")
    print(response.output_text)

    # Add the REAL assistant response
    messages.append(
        {
            "role": "assistant",
            "content": response.output_text
        }
    )

    print("\n=========================================")
    print(messages)
    print("=========================================")

    user_response = input(
        "\nDo you want to continue?\n"
        "Press 1: Continue\n"
        "Any other key: Stop\n"
    )

    if user_response != "1":
        break