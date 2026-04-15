print("Engine file loaded")
import json

class Rule:
    def __init__(self, conditions, conclusion):
        self.conditions = conditions
        self.conclusion = conclusion

def load_rules(filename):
    with open(filename, "r") as file:
        data = json.load(file)
        return [Rule(rule["if"], rule["then"]) for rule in data]

def forward_chaining(facts, rules):
    inferred = set(facts)
    steps = []

    while True:
        new_fact = False

        for rule in rules:
            if all(cond in inferred for cond in rule.conditions):
                if rule.conclusion not in inferred:
                    inferred.add(rule.conclusion)
                    steps.append({
                        "rule": f"{rule.conditions} -> {rule.conclusion}",
                        "new_fact": rule.conclusion
                    })
                    new_fact = True

        if not new_fact:
            break

    return inferred, steps