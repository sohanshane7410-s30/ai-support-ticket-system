def analyze_ticket(issue):
    issue = issue.lower()

    if "login" in issue:
        return "Authentication Issue → Reset password or check SSO"

    elif "slow" in issue:
        return "Performance Issue → Check server load or cache"

    elif "database" in issue:
        return "DB Issue → Check connection and logs"

    else:
        return "Unknown Issue → Escalate to L2 support"


while True:
    user_input = input("Enter ticket issue: ")

    if user_input == "exit":
        break

    print("AI Suggestion:", analyze_ticket(user_input))