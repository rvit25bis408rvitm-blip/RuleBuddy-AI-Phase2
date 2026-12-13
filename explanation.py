
# RuleBuddy AI - Explanation Module

def explain_answer(answer, facts_used=None, rules_used=None):

    explanation = []

    explanation.append("Answer: " + str(answer))

    if facts_used:
        explanation.append("Facts used:")
        for fact in facts_used:
            explanation.append("- " + str(fact))

    if rules_used:
        explanation.append("Rules applied:")
        for rule in rules_used:
            explanation.append("- " + str(rule))

    if not facts_used and not rules_used:
        explanation.append("No supporting facts or rules were provided.")

    return "\n".join(explanation)
