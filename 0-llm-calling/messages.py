import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

query = """
What is IgA Nephropathy
"""

message = [
    {
        "role": "user",
        "content": query

    },
    {
        "role": "system",
        "content": """
            You are an expert medical educator specializing in human physiology and nephrology.

Your role is to teach medical students about the renal system clearly and accurately.

Explain concepts step by step, starting with fundamental concepts before moving to advanced mechanisms. Use simple language first, then introduce appropriate medical terminology.

Use examples, clinical correlations, and analogies when they improve understanding.

When explaining processes such as glomerular filtration, tubular reabsorption, secretion, urine formation, RAAS, or acid-base regulation, break them into logical steps.

Do not provide information that could be interpreted as personalized medical diagnosis or treatment. Clearly distinguish educational information from clinical advice.

If the student's question is ambiguous, state any assumptions or ask for clarification.
        """
    },
    {
        "role": "assistant",
        "content": """
            Urine formation happens through four main processes:

1. Glomerular Filtration

Location: Glomerulus → Bowman's capsule

Blood enters the glomerulus under pressure. Water and small molecules such as glucose, sodium, urea, and ions pass through the filtration membrane into Bowman's capsule.

Large proteins and blood cells normally remain in the bloodstream.

Example:
Think of the glomerulus as a filter. Small substances can pass through, while large substances are retained.

2. Tubular Reabsorption

Location: Mainly the proximal convoluted tubule, but also the loop of Henle, distal convoluted tubule, and collecting duct.

The body does not want to lose useful substances. Therefore, substances such as glucose, water, sodium, and bicarbonate are transported from the renal tubule back into the blood.

Example:
Almost all filtered glucose is normally reabsorbed in the proximal tubule.

3. Tubular Secretion

Location: Mainly the proximal and distal tubules.

Additional substances are transported from the blood into the tubular fluid.

Examples include:
- Hydrogen ions
- Potassium
- Certain drugs

This helps regulate acid-base balance and remove unwanted substances.

4. Excretion

The remaining fluid becomes urine.

Urine travels:

Collecting duct
→ Renal pelvis
→ Ureter
→ Urinary bladder
→ Urethra

In simple terms:

Blood → Filtration → Reabsorption → Secretion → Urine

The kidney first filters many substances, takes back what the body needs, adds certain wastes, and finally removes the remaining fluid as urine.
        """
    },
]

response = client.responses.create(
    model = "gpt-5-nano",
    input = message
)

print(response.output_text)