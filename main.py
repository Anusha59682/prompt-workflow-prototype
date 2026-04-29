from prompts import ZERO_SHOT_PROMPT, FEW_SHOT_PROMPT

# Simulated AI responses (we pretend these came from an LLM)

zero_shot_response = """
Machine Learning is a field of computer science where machines learn from data
and improve their performance without being explicitly programmed.
"""

few_shot_response = """
Machine Learning means teaching a computer using examples so it can learn patterns
and make decisions on its own, just like how students learn from practice.
"""

print("ZERO-SHOT PROMPT:")
print(ZERO_SHOT_PROMPT)
print("ZERO-SHOT RESPONSE:")
print(zero_shot_response)

print("\n----------------------------\n")

print("FEW-SHOT PROMPT:")
print(FEW_SHOT_PROMPT)
print("FEW-SHOT RESPONSE:")
print(few_shot_response)