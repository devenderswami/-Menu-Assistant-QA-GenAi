"""
Configuration file for Weather Travel Advisor.
Handles loading the system prompt from prompt.txt file.
"""

import os


def load_system_prompt() -> str:
    """Load the system prompt from prompt.txt file."""
    #
    # The prompt.txt file is in the parent directory of the parent directory
    SYSTEM_PROMPT = os.path.join(os.path.dirname(__file__), "../prompt.txt")
    # TODO: Open and read the prompt file
    try:
        with open(SYSTEM_PROMPT,"r") as f:
            return f.read().strip()

    except FileNotFoundError:
        raise FileNotFoundError(f"Prompt file not found at {SYSTEM_PROMPT}")
    except Exception as e:
        raise RuntimeError(f"Error reading prompt file: {e}")



def get_system_prompt() -> str:
    """Get the system prompt with placeholders for weather data and user query."""
    return load_system_prompt()

SYSTEM_PROMPT = get_system_prompt()
