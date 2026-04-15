from engine import load_rules, forward_chaining

def display_menu():
    print("\n===== EXPERT SYSTEM =====")
    print("1. Enter Symptoms")
    print("2. View Rules")
    print("3. Run Diagnosis")
    print("4. Exit")

def main():
    rules = load_rules("rules.json")
    facts = []

    while True:
        display_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            user_input = input("Enter symptoms (comma separated): ")
            facts = [x.strip().lower() for x in user_input.split(",")]
            print("Facts stored:", facts)

        elif choice == "2":
            print("\nRules:")
            for r in rules:
                print(f"IF {r.conditions} THEN {r.conclusion}")

        elif choice == "3":
            if not facts:
                print("⚠️ Please enter symptoms first!")
                continue

            result, steps = forward_chaining(facts, rules)

            print("\n🧠 Inference Steps:")
            for step in steps:
                print(f"Applied: {step['rule']} → {step['new_fact']}")

            print("\n✅ Final Conclusions:")
            print(", ".join(result))

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()