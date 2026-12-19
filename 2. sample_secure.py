
"""
SECURECODE INSPECTOR
Example of safer Python coding practices.
"""

import ast
import os
import json


# Improvement 1: Read sensitive configuration
# from an environment variable.
API_PASSWORD = os.environ.get("APP_PASSWORD")


# Improvement 2: Use literal_eval instead of eval.
def calculate_expression(user_input):
    try:
        return ast.literal_eval(user_input)
    except (ValueError, SyntaxError):
        return "Invalid input"


# Improvement 3: Parse structured data safely.
def read_json_data(json_text):
    try:
        return json.loads(json_text)
    except json.JSONDecodeError:
        return None


# Improvement 4: Avoid storing database secrets
# directly in the source code.
DATABASE_SECRET = os.environ.get("DATABASE_SECRET")


def main():
    print("Secure coding example loaded.")
    print("Sensitive configuration is read from the environment.")


if __name__ == "__main__":
    main()
