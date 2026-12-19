
# SecureCode Inspector – Python Code Security Auditor

## About the Project

SecureCode Inspector is a Python-based security auditing tool developed as part of the CodeAlpha Cyber Security Internship.

The application uses Bandit, a Python security analysis tool, to scan Python source files and identify potential security issues. It displays the findings and provides recommendations to encourage safer coding practices.

## Features

- Select Python files for security analysis.
- Scan source code using Bandit.
- Display potential security findings.
- Identify issue severity levels.
- Show security recommendations.
- Export audit reports as text files.
- Support reports even when no findings are detected.
- Includes vulnerable and improved sample programs for demonstration.

## Technologies Used

- Python
- Tkinter – Graphical User Interface
- Bandit – Python Static Security Analysis
- JSON – Processing scan results
- CSV/TXT file handling – Report management

## Project Files

| File | Description |
|---|---|
| `securecode_inspector.py` | Main security auditing application |
| `sample_vulnerable.py` | Intentionally insecure sample for scanning |
| `sample_secure.py` | Example demonstrating safer coding practices |
| `Vulnerable_Code_Audit_Report.txt` | Report from the vulnerable sample |
| `Secure_Code_Audit_Report.txt` | Report from the improved sample |

## Security Checks Demonstrated

The vulnerable sample demonstrates potential issues such as:

- Hardcoded passwords and secrets.
- Unsafe use of `eval()`.
- Shell command execution.
- Risky subprocess usage.

The improved sample demonstrates safer alternatives, including environment-based configuration and safer input parsing.

## Installation

Make sure Python is installed.

Install Bandit using:

```bash
python -m pip install bandit
```

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python securecode_inspector.py
```

4. Select a Python file.
5. Click the scan button.
6. Review the findings and recommendations.
7. Export the audit report.

## Testing

Two sample programs were used to demonstrate the scanner:

**1. Vulnerable Sample**

The scanner identified multiple potential security issues, including unsafe evaluation and hardcoded credentials.

**2. Improved Sample**

Bandit reported no findings for the supplied improved sample.

Note: A scan with no reported findings does not guarantee that a program is completely secure. Manual code review and additional testing are also important.

## Learning Outcomes

- Understanding common Python security weaknesses.
- Learning how static code analysis works.
- Using Bandit for security auditing.
- Understanding secure coding practices.
- Interpreting scan results and documenting recommendations.

## Internship

Developed as part of the CodeAlpha Cyber Security Internship.

**Developed by: Rakshitha Srinivasan**
