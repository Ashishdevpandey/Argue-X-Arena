import json
import os

RULES_FILE = os.path.join(os.path.dirname(__file__), "rules.json")
GLOBAL_RULES_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "debate_rules.txt")

class RuleSystem:
    def __init__(self):
        self.rules = self.load_rules()

    def get_global_rules(self):
        """Reads rules from the persistent debate_rules.txt file."""
        if os.path.exists(GLOBAL_RULES_PATH):
            try:
                with open(GLOBAL_RULES_PATH, "r") as f:
                    return f.read().strip()
            except:
                return ""
        return ""

    def load_rules(self):
        if os.path.exists(RULES_FILE):
            try:
                with open(RULES_FILE, "r") as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_rules(self):
        with open(RULES_FILE, "w") as f:
            json.dump(self.rules, f, indent=4)

    def add_rule(self, rule_text):
        if rule_text and rule_text not in self.rules:
            self.rules.append(rule_text)
            self.save_rules()

    def get_all_rules(self):
        return self.rules

    def get_rules_string(self):
        if not self.rules:
            return "No specific rules set."
        return "\n".join([f"- {rule}" for rule in self.rules])

rule_system = RuleSystem()
