import re

def check_strength(password):
    score = 0
    remarks = []

    if len(password) >= 8:
        score += 1
    else:
        remarks.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        remarks.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        remarks.append("Add at least one number.")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        remarks.append("Add at least one special character.")

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, remarks


password = input("Enter your password: ")
strength, remarks = check_strength(password)

print(f"\nPassword Strength: {strength}")

with open("report.txt", "w") as file:
    file.write(f"Password Strength: {strength}\n")
    if remarks:
        file.write("Suggestions:\n")
        for r in remarks:
            file.write(f"- {r}\n")

print("Report saved in report.txt")
