from strength_checker import check_password_strength

password = input("Enter password: ")
result = check_password_strength(password)

print("\nPassword Strength:", result["strength"])
print("Score:", result["score"], "/5")

if result["feedback"]:
    print("Suggestions:")
    for tip in result["feedback"]:
        print("-", tip)
