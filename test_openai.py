import sys
sys.path.append("src")  # tell Python to look in ./src for modules

from common.llm import chat

print(chat(
    "Say 'hello Ernesto' in 5 words max.",
    system="Be friendly and brief.",
    temperature=0.2
))
