
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess
import sys
import json
import os
from datetime import datetime

# ==========================================
# BLOOD VELVET NOIR THEME
# ==========================================

BG = "#09090C"
CARD = "#241018"
PANEL = "#321522"
BURGUNDY = "#641E35"
ACCENT = "#C05A78"
HIGHLIGHT = "#E4A0B2"
TEXT = "#F5EDEF"
MUTED = "#BFAAB1"

HIGH = "#FF647C"
MEDIUM = "#E5A45B"
LOW = "#A88BE0"
SUCCESS = "#79C9A4"

selected_file = ""
last_results = []
last_scan_completed = False

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("SecureCode Inspector | Python Security Auditor")
root.geometry("1050x720")
root.minsize(850, 600)
root.configure(bg=BG)

# ==========================================
# STYLING
# ==========================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=PANEL,
    foreground=TEXT,
    fieldbackground=PANEL,
    rowheight=34,
    borderwidth=0,
    font=("Segoe UI", 9)
)

style.configure(
    "Treeview.Heading",
    background=BURGUNDY,
    foreground=TEXT,
    font=("Segoe UI", 9, "bold"),
    relief="flat"
)

style.map(
    "Treeview",
    background=[("selected", ACCENT)],
    foreground=[("selected", "#FFFFFF")]
)

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=28, pady=(22, 10))

tk.Label(
    header,
    text="SECURECODE",
    font=("Segoe UI", 25, "bold"),
    fg=HIGHLIGHT,
    bg=BG
).pack(anchor="w")

tk.Label(
    header,
    text="INSPECTOR  /  PYTHON SECURITY AUDITOR",
    font=("Segoe UI", 10, "bold"),
    fg=MUTED,
    bg=BG
).pack(anchor="w", pady=(2, 0))

tk.Label(
    header,
    text="Inspect code. Identify risks. Improve security.",
    font=("Segoe UI", 10),
    fg=TEXT,
    bg=BG
).pack(anchor="w", pady=(8, 0))

# ==========================================
# FILE SELECTION
# ==========================================

file_card = tk.Frame(root, bg=CARD, padx=18, pady=16)
file_card.pack(fill="x", padx=28, pady=10)

tk.Label(
    file_card,
    text="SELECT PYTHON FILE",
    font=("Segoe UI", 10, "bold"),
    fg=HIGHLIGHT,
    bg=CARD
).pack(anchor="w")

file_row = tk.Frame(file_card, bg=CARD)
file_row.pack(fill="x", pady=(10, 0))

file_label = tk.Label(
    file_row,
    text="No file selected",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=PANEL,
    anchor="w",
    padx=12,
    pady=11
)
file_label.pack(side="left", fill="x", expand=True, padx=(0, 10))

def choose_file():
    global selected_file, last_scan_completed

    path = filedialog.askopenfilename(
        title="Select Python File",
        filetypes=[("Python files", "*.py")]
    )

    if path:
        selected_file = path
        last_scan_completed = False

        file_label.config(
            text=os.path.basename(path),
            fg=TEXT
        )

        status_label.config(
            text="Python file selected. Ready to scan.",
            fg=SUCCESS
        )

select_button = tk.Button(
    file_row,
    text="BROWSE FILE",
    command=choose_file,
    bg=BURGUNDY,
    fg=TEXT,
    activebackground=ACCENT,
    activeforeground=TEXT,
    font=("Segoe UI", 9, "bold"),
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2"
)
select_button.pack(side="right")

# ==========================================
# SUMMARY CARDS
# ==========================================

summary_frame = tk.Frame(root, bg=BG)
summary_frame.pack(fill="x", padx=28, pady=10)

summary_cards = {}

for title, color in [
    ("HIGH", HIGH),
    ("MEDIUM", MEDIUM),
    ("LOW", LOW),
    ("TOTAL FINDINGS", HIGHLIGHT)
]:
    card = tk.Frame(
        summary_frame,
        bg=CARD,
        padx=16,
        pady=12
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 9, "bold"),
        fg=color,
        bg=CARD
    ).pack(anchor="w")

    number = tk.Label(
        card,
        text="0",
        font=("Segoe UI", 23, "bold"),
        fg=TEXT,
        bg=CARD
    )

    number.pack(anchor="w", pady=(4, 0))
    summary_cards[title] = number

# ==========================================
# SECURITY FINDINGS TABLE
# ==========================================

results_card = tk.Frame(
    root,
    bg=CARD,
    padx=16,
    pady=14
)

results_card.pack(
    fill="both",
    expand=True,
    padx=28,
    pady=10
)

tk.Label(
    results_card,
    text="SECURITY FINDINGS",
    font=("Segoe UI", 11, "bold"),
    fg=HIGHLIGHT,
    bg=CARD
).pack(anchor="w", pady=(0, 10))

table_frame = tk.Frame(results_card, bg=CARD)
table_frame.pack(fill="both", expand=True)

columns = (
    "ID",
    "Severity",
    "Issue",
    "Line",
    "Confidence"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=5
)

widths = {
    "ID": 75,
    "Severity": 100,
    "Issue": 470,
    "Line": 65,
    "Confidence": 110
}

for column in columns:
    tree.heading(column, text=column)
    tree.column(
        column,
        width=widths[column],
        anchor="w"
    )

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

tree.tag_configure("HIGH", foreground=HIGH)
tree.tag_configure("MEDIUM", foreground=MEDIUM)
tree.tag_configure("LOW", foreground=LOW)

# ==========================================
# SECURITY RECOMMENDATIONS
# ==========================================

recommendations = {
    "B105": (
        "Avoid hardcoding passwords or secrets. "
        "Use environment variables or a secure secrets manager."
    ),

    "B106": (
        "Avoid hardcoded sensitive arguments. "
        "Load configuration securely."
    ),

    "B108": (
        "Use safe temporary-file handling instead of "
        "predictable temporary paths."
    ),

    "B301": (
        "Avoid unsafe deserialization. "
        "Use safer data formats such as JSON for untrusted data."
    ),

    "B307": (
        "Avoid eval(). Use safer alternatives such as "
        "ast.literal_eval() when appropriate."
    ),

    "B602": (
        "Avoid shell execution with untrusted input. "
        "Prefer subprocess calls with argument lists."
    ),

    "B603": (
        "Validate inputs and use trusted executable paths "
        "when calling subprocess."
    ),

    "B324": (
        "Use modern cryptographic hash algorithms "
        "where security is required."
    ),

    "B506": (
        "Use safe YAML loading instead of unsafe YAML loading."
    ),

    "B404": (
        "Review subprocess usage and ensure commands "
        "and inputs are trusted."
    ),

    "B110": (
        "Avoid silently ignoring exceptions. "
        "Handle errors explicitly."
    )
}

def get_recommendation(issue_id):
    return recommendations.get(
        issue_id,
        "Review this code carefully, validate inputs, "
        "and follow Python secure coding practices."
    )

# ==========================================
# RUN SECURITY SCAN
# ==========================================

def run_scan():
    global last_results, last_scan_completed

    if not selected_file:
        messagebox.showwarning(
            "No File Selected",
            "Please select a Python file first."
        )
        return

    last_scan_completed = False
    last_results = []

    status_label.config(
        text="Scanning Python code...",
        fg=MEDIUM
    )

    root.update_idletasks()

    try:
        command = [
            sys.executable,
            "-m",
            "bandit",
            "-f",
            "json",
            "-q",
            selected_file
        ]

        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=60
        )

        if not process.stdout.strip():
            raise RuntimeError(
                process.stderr.strip()
                or "Bandit did not return scan results."
            )

        report = json.loads(process.stdout)
        last_results = report.get("results", [])

        for item in tree.get_children():
            tree.delete(item)

        counts = {
            "HIGH": 0,
            "MEDIUM": 0,
            "LOW": 0
        }

        for finding in last_results:
            severity = finding.get(
                "issue_severity", "LOW"
            ).upper()

            if severity not in counts:
                severity = "LOW"

            counts[severity] += 1

            tree.insert(
                "",
                "end",
                values=(
                    finding.get("test_id", "N/A"),
                    severity,
                    finding.get(
                        "issue_text",
                        "No description"
                    ),
                    finding.get("line_number", "N/A"),
                    finding.get(
                        "issue_confidence",
                        "N/A"
                    )
                ),
                tags=(severity,)
            )

        summary_cards["HIGH"].config(
            text=str(counts["HIGH"])
        )

        summary_cards["MEDIUM"].config(
            text=str(counts["MEDIUM"])
        )

        summary_cards["LOW"].config(
            text=str(counts["LOW"])
        )

        summary_cards["TOTAL FINDINGS"].config(
            text=str(len(last_results))
        )

        # Mark scan as completed even if no findings exist.
        last_scan_completed = True

        status_label.config(
            text="Scan completed successfully.",
            fg=SUCCESS
        )

        if not last_results:
            messagebox.showinfo(
                "Scan Complete",
                "No findings were reported by Bandit."
            )

    except subprocess.TimeoutExpired:
        status_label.config(
            text="Scan timed out.",
            fg=HIGH
        )

        messagebox.showerror(
            "Timeout",
            "The scan took too long. Please try again."
        )

    except json.JSONDecodeError:
        status_label.config(
            text="Could not read scan results.",
            fg=HIGH
        )

        messagebox.showerror(
            "Scan Error",
            "Bandit returned results in an unexpected format."
        )

    except Exception as error:
        status_label.config(
            text="Scan failed.",
            fg=HIGH
        )

        messagebox.showerror(
            "Scan Error",
            str(error)
        )

# ==========================================
# VIEW RECOMMENDATION
# ==========================================

def show_recommendation():
    selected = tree.selection()

    if not selected:
        messagebox.showinfo(
            "Select Finding",
            "Please select a security finding from the table."
        )
        return

    values = tree.item(selected[0], "values")

    issue_id = values[0]
    issue = values[2]

    recommendation = get_recommendation(issue_id)

    messagebox.showinfo(
        "Security Recommendation",
        f"Finding: {issue_id}\n\n"
        f"Issue:\n{issue}\n\n"
        f"Recommended Action:\n{recommendation}"
    )

# ==========================================
# EXPORT AUDIT REPORT
# ==========================================

def export_report():

    if not selected_file:
        messagebox.showwarning(
            "No File",
            "Please select a Python file first."
        )
        return

    if not last_scan_completed:
        messagebox.showinfo(
            "No Scan",
            "Please run a security scan before exporting."
        )
        return

    save_path = filedialog.asksaveasfilename(
        title="Save Security Audit Report",
        defaultextension=".txt",
        initialfile="SecureCode_Audit_Report.txt",
        filetypes=[("Text files", "*.txt")]
    )

    if not save_path:
        return

    try:
        with open(
            save_path,
            "w",
            encoding="utf-8"
        ) as report_file:

            report_file.write(
                "SECURECODE INSPECTOR\n"
                "PYTHON SECURITY AUDIT REPORT\n"
            )

            report_file.write("=" * 55 + "\n")

            report_file.write(
                f"File: {os.path.basename(selected_file)}\n"
            )

            report_file.write(
                f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"
            )

            report_file.write(
                f"Total Findings: {len(last_results)}\n"
            )

            report_file.write("=" * 55 + "\n\n")

            if not last_results:
                report_file.write(
                    "RESULT: No findings were reported by Bandit.\n\n"
                )

                report_file.write(
                    "NOTE: This result does not guarantee that "
                    "the file is completely secure. Static analysis "
                    "may not detect every security issue.\n"
                )

            else:
                for index, finding in enumerate(
                    last_results,
                    start=1
                ):

                    issue_id = finding.get(
                        "test_id", "N/A"
                    )

                    report_file.write(
                        f"FINDING {index}\n"
                    )

                    report_file.write("-" * 40 + "\n")

                    report_file.write(
                        f"ID: {issue_id}\n"
                    )

                    report_file.write(
                        f"Severity: {finding.get('issue_severity', 'N/A')}\n"
                    )

                    report_file.write(
                        f"Issue: {finding.get('issue_text', 'N/A')}\n"
                    )

                    report_file.write(
                        f"Line: {finding.get('line_number', 'N/A')}\n"
                    )

                    report_file.write(
                        f"Confidence: {finding.get('issue_confidence', 'N/A')}\n"
                    )

                    report_file.write(
                        "Recommendation: "
                        + get_recommendation(issue_id)
                        + "\n\n"
                    )

        status_label.config(
            text="Audit report exported successfully.",
            fg=SUCCESS
        )

        messagebox.showinfo(
            "Export Successful",
            "Your security audit report has been saved."
        )

    except OSError as error:
        messagebox.showerror(
            "Export Error",
            str(error)
        )

# ==========================================
# ACTION BUTTONS
# ==========================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(fill="x", padx=28, pady=(4, 8))

def create_button(parent, text, command, color):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=TEXT,
        activebackground=ACCENT,
        activeforeground=TEXT,
        font=("Segoe UI", 9, "bold"),
        relief="flat",
        padx=18,
        pady=11,
        cursor="hand2"
    )

create_button(
    button_frame,
    "RUN SECURITY SCAN",
    run_scan,
    BURGUNDY
).pack(side="left", padx=(0, 8))

create_button(
    button_frame,
    "VIEW RECOMMENDATION",
    show_recommendation,
    PANEL
).pack(side="left", padx=8)

create_button(
    button_frame,
    "EXPORT REPORT",
    export_report,
    PANEL
).pack(side="left", padx=8)

# ==========================================
# STATUS BAR
# ==========================================

status_label = tk.Label(
    root,
    text="Ready. Select a Python file to begin.",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG,
    anchor="w"
)

status_label.pack(
    fill="x",
    padx=32,
    pady=(4, 18)
)

# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()
