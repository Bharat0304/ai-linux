# runtime/policy.py
def allow_tool(name: str, args) -> bool:
    # Simple policy: block dangerous tools; add confirmations for writes
    spec = REGISTRY.get(name)
    if not spec:
        return False
    if spec.dangerous:
        return False
    return True
