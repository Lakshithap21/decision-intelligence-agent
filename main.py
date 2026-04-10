memory = []

def store_decision(decision, context, outcome):
    memory.append({
        "decision": decision,
        "context": context,
        "outcome": outcome
    })

def get_past_decisions():
    return memory

store_decision("Use feature A", "Low cost", "Success")

print(get_past_decisions())
