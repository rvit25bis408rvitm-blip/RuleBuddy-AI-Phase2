
# RuleBuddy AI - Inference Engine


# 1. Unification
def unify(pattern, fact):
    """
    Check whether a pattern matches a fact.
    """

    if len(pattern) != len(fact):
        return None

    substitution = {}

    for p, f in zip(pattern, fact):

        if p == f:
            continue

        elif isinstance(p, str) and p.isupper():

            if p in substitution:
                if substitution[p] != f:
                    return None
            else:
                substitution[p] = f

        else:
            return None

    return substitution


# 2. Forward Chaining
def forward_chain(facts, rules, trace=None):
    """
    Derive new facts from existing facts using rules.
    """

    new_facts = list(facts)
    if trace is None:
        trace = []
    changed = True

    while changed:
        changed = False

        for rule_number, rule in enumerate(rules, start=1):
            condition = rule["condition"]

            if isinstance(condition, str):
                conditions = [condition]
            else:
                conditions = condition

            conclusion = rule["conclusion"]

            if all(item in new_facts for item in conditions):
                if conclusion not in new_facts:
                    new_facts.append(conclusion)
                    trace.append({
                        "rule_number": rule_number,
                        "conditions_satisfied": list(conditions),
                        "conclusion_derived": conclusion,
                    })
                    changed = True

    return new_facts


# 3. Backward Chaining
def backward_chain(goal, facts, rules, active_goals=None, trace=None):
    """
    Check whether a goal can be proved using facts and rules.
    """

    if active_goals is None:
        active_goals = set()

    if trace is None:
        trace = []

    trace.append({"event": "goal_checked", "goal": goal})

    # Stop this branch if the goal is already being explored.
    if goal in active_goals:
        trace.append({"event": "goal_result", "goal": goal, "result": False})
        return False

    # Check whether the goal is already a known fact.
    if goal in facts:
        trace.append({"event": "known_fact", "goal": goal, "result": True})
        return True

    # Check the rules to find the required conclusion.
    active_goals.add(goal)
    try:
        for rule_number, rule in enumerate(rules, start=1):
            condition = rule["condition"]

            if isinstance(condition, str):
                conditions = [condition]
            else:
                conditions = condition

            if rule["conclusion"] == goal:
                trace.append({
                    "event": "rule_selected",
                    "goal": goal,
                    "rule_number": rule_number,
                    "conditions": conditions,
                })
                all_conditions_proved = True
                for condition in conditions:
                    condition_proved = backward_chain(
                        condition, facts, rules, active_goals, trace
                    )
                    trace.append({
                        "event": "condition_result",
                        "goal": goal,
                        "condition": condition,
                        "proved": condition_proved,
                    })
                    if not condition_proved:
                        all_conditions_proved = False

                if all_conditions_proved:
                    trace.append({"event": "goal_result", "goal": goal, "result": True})
                    return True
    finally:
        active_goals.remove(goal)

    trace.append({"event": "goal_result", "goal": goal, "result": False})
    return False
