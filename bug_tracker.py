"""
-----------------------------------------------------------------------
ASSIGNMENT 11A REVISED: THE BUG TRACKING LOG
-----------------------------------------------------------------------
[ ] 1. Program uses a while loop to keep asking for bugs.
[ ] 2. Uses the datetime module to get a timestamp format.
[ ] 3. Stores the timestamp, file name, description, and priority in a dictionary.
[ ] 4. Uses `with open("bug_log.txt", "a")` to append to the file safely.
[ ] 5. The bug_log.txt file is formatted neatly with newlines.
-----------------------------------------------------------------------
"""
"""
-----------------------------------------------------------------------
Name:Joshua Kline
DATE: [11/2/2026]
FILE: bug_tracker.py
-----------------------------------------------------------------------
"""
import datetime
def save_to_file(bug_data):
    with open("bug_log.txt", "a") as file:
        for timestamp, bug_info in bug_data.items():
            file.write(
                f"[{timestamp}]\n"
                f"File: {bug_info[0]}\n"
                f"Description: {bug_info[1]}\n"
                f"priority: {bug_info[2]}\n"
                "----------------------------------------------------------------------\n"
        )

while True:
    choice = input ("\nEnter 'log' to record a bug or 'quit' to stop: ")
    if choice.lower() == 'quit':
        break
    elif choice.lower() == "log":
        file_name = input ("File name: ")
        description = input ("Description of error: ")
        priority = input ("Priority (High, Medium, Low): ")
        current_time = datetime.datetime.now()
        timestamp_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
        bug_data = {timestamp_str: [file_name, description, priority]}
        save_to_file(bug_data)
    else:
        print("Enter 'log or 'quit")