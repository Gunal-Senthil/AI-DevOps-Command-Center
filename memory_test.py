from memory.history import Memory

memory = Memory()

memory.add(
    "check cpu",
    {"tool": "linux", "action": "cpu"},
    "CPU 15%"
)

memory.add(
    "check pods",
    {"tool": "kubernetes", "action": "pods"},
    "10 Pods Running"
)

print(memory.last())

print()

print(memory.all())