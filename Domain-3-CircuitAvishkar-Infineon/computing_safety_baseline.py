"""
CircuitAvishkar 2.0 / Infineon — Computing and digital-safety baseline.
Run: python computing_safety_baseline.py
This is a learning quiz. Read each question and choose A, B, C or D.
The score is generated from your actual answers during execution.
"""

questions = [
    ("Which component executes program instructions?",
     ["A. RAM", "B. CPU", "C. Monitor", "D. Keyboard"], "B",
     "The CPU executes instructions."),
    ("What is the main role of an operating system?",
     ["A. Manage hardware and software resources", "B. Increase screen size",
      "C. Replace all applications", "D. Clean the keyboard"], "A",
     "An operating system manages resources and provides services to applications."),
    ("Which is a folder?",
     ["A. A container used to organise files", "B. A processor",
      "C. A web browser", "D. A type of RAM"], "A",
     "Folders organise files and other folders."),
    ("Which command displays the current directory in Windows Command Prompt?",
     ["A. cd", "B. dir", "C. cd (with no arguments)", "D. cls"], "C",
     "In Windows Command Prompt, cd with no arguments displays the current directory."),
    ("What is the safest response to an unexpected email attachment?",
     ["A. Open it immediately", "B. Forward it to everyone",
      "C. Verify the sender and avoid opening suspicious files", "D. Disable security"], "C",
     "Verify unexpected messages and follow your organisation's security guidance."),
    ("What should you do before using unfamiliar lab equipment?",
     ["A. Experiment without guidance", "B. Follow approved instructions and ask the supervisor",
      "C. Ignore warning labels", "D. Use damaged cables"], "B",
     "Use equipment only with approved instructions and supervision."),
    ("Which is a strong account-security practice?",
     ["A. Reuse one password everywhere", "B. Share passwords with friends",
      "C. Use unique passwords and multi-factor authentication", "D. Write passwords on a public board"], "C",
     "Unique passwords and multi-factor authentication improve account security."),
    ("What does a file extension commonly indicate?",
     ["A. File type or format", "B. File owner's age",
      "C. Computer temperature", "D. Internet speed"], "A",
     "Extensions such as .txt or .py commonly indicate a file format."),
]

def main():
    score = 0
    print("CircuitAvishkar 2.0 — Computing & Digital Safety Baseline")
    print("Choose A, B, C or D. Answer honestly; this is a learning baseline.\n")

    for index, (question, options, answer, explanation) in enumerate(questions, start=1):
        print(f"{index}. {question}")
        for option in options:
            print("   " + option)
        choice = input("Your answer: ").strip().upper()
        if choice == answer:
            score += 1
            print("Correct.")
        else:
            print("Not quite. Correct answer:", answer)
        print("Explanation:", explanation, "\n")

    print(f"Your result: {score}/{len(questions)} ({score / len(questions) * 100:.1f}%)")
    print("Record this result in project-log.md. It is a practice baseline, not an official certification.")

if __name__ == "__main__":
    main()
