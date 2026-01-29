from llm_guard.input_scanners import PromptInjection, Toxicity
from llm_guard.output_scanners import Toxicity as OutputToxicity

# ===============================
# Input scanners (before LLM)
# ===============================
input_scanners = [
    PromptInjection(),
    Toxicity(),
]

# ===============================
# Output scanners (after LLM)
# ===============================
output_scanners = [
    OutputToxicity(),
]
