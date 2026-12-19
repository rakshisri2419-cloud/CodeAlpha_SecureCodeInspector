
"""
SECURECODE INSPECTOR
Intentionally insecure sample for static security review.

Do not execute this file.
"""

import subprocess

# Finding 1: Hardcoded password
API_PASSWORD = "demo-password-123"

# Finding 2: Unsafe evaluation of input
def calculate_expression(user_input):
    return eval(user_input)


# Finding 3: Shell command execution
def display_message(user_message):
    subprocess.run(
        "echo " + user_message,
        shell=True,
        capture_output=True,
        text=True
    )


# Finding 4: Sensitive information in source code
DATABASE_SECRET = "sample-database-secret"


# These functions are examples for scanning only.
# They are deliberately not called.
