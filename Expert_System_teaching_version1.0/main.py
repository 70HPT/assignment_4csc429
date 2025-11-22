from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    # TODO: Ask more questions to collect facts for reasoning
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    if input("Do you need ai acceleration? (y/n): ").lower().startswith("y"):
        facts.append("needs_ai_accel")
    if input("Do you need a large screen? (y/n): ").lower().startswith("y"):
        facts.append("large_screen")
    if input("Do you travel often? (y/n): ").lower().startswith("y"):
        facts.append("travel_often")

# this reduces the user error in just y/n questions
    budget = input ("What is your budget? (low/medium/high): ").strip().lower()
    if budget == "low":
        facts.append("budget_low")
    elif budget == "medium":
        facts.append("budget_medium")
    elif budget == "high":
        facts.append("budget_high")

    use = input ("What would you use this for? (gaming/creative/office): ").strip().lower()
    if use == "gaming":
        facts.append("gaming")
    elif use == "creative":
        facts.append("creative_work")
    elif use == "office":
        facts.append("office_only")

    os = input ("What OS would you like to run? (windows/macos/linux): ").strip().lower()
    if os == "windows":
        facts.append("pref_os_windows")
    elif os == "macos":
        facts.append("pref_os_macos")
    elif os == "linux":
        facts.append("pref_os_linux")
    # no idea which is better, but I've heard that linux is great
    return facts

def main():
    # TODO: Load rules, create engine, assert facts, and run inference
    rules = load_rules(KB_PATH)
    engine = ForwardChainingEngine(rules)
    initial_facts = collect_initial_facts() # user-provided facts
    engine.assert_facts(initial_facts)
    engine.run()
    results = engine.conclusions()      # Show results

    print("\n=== Inference Results ===")
    if results["recommendations"]:
        print("Recommendations:")
        for r in results["recommendations"]:
            print(" -", r)
    else:
        print("No recommendations inferred.")

    if results["specs"]:
        print("\nSpecs Matched:")
        for s in results["specs"]:
            print(" -", s)

    if results["other"]:
        print("\nOther Facts:")
        for f in results["other"]:
            print(" -", f)

    # trace of rule firings
    print("\n=== Trace (Rule Firings) ===")
    for step in engine.trace:
        print(f"Fired: {step['rule_name']} | Added fact: {step['added']}")

if __name__ == "__main__":
    main()
