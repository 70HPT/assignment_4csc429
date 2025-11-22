from dataclasses import dataclass
from typing import List, Set, Dict, Any

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule]):
        self.rules = rules
        self.facts: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

    def assert_facts(self, initial: List[str]) -> None:
        """Store initial facts into the working memory."""
        self.facts.update(initial)

    def can_fire(self, rule: Rule) -> bool:
        """TODO: Return True if all antecedents are true and consequent not yet known."""
        for ant in rule.antecedents:
            if ant not in self.facts:
                return False

        if rule.consequent in self.facts:
            return False

        return True

    def run(self) -> None:
        """TODO: Implement the forward chaining loop."""
        # while there are rules that can fire:
        #     select one rule (students decide tie-breaking)
        #     add its consequent to facts
        #     record in trace
        while True:
            candidates = [r for r in self.rules if self.can_fire(r)]
            if not candidates:
                break
            # tie - brek
            rule_to_fire = max(candidates, key=lambda r: r.priority)

            # recording of state for trace
            before = set(self.facts)
            self.facts.add(rule_to_fire.consequent)
            after = set(self.facts)
            self.trace.append({
                "rule_name": rule_to_fire.name,
                "rule": rule_to_fire,
                "before": before,
                "added": rule_to_fire.consequent,
                "after": after,
            })


    def conclusions(self) -> Dict[str, List[str]]:
        """TODO: Return separated results (recommendations, specs, other facts)."""
        results: Dict[str, List[str]] = {
            "recommendations": [],
            "specs": [],
            "other": [],
        }

        for fact in self.facts:
            if fact.startswith("recommend:"):
                results["recommendations"].append(fact[len("recommend:"):])
            elif fact.startswith("spec:"):
                results["specs"].append(fact[len("spec:"):])
            else:
                results["other"].append(fact)

        return results
