from core.planner import Planner

planner = Planner()

tests = [
    "hello",
    "list files",
    "show current user",
    "analyze my system",
]

for t in tests:
    print("=" * 40)
    print(t)
    print(planner.plan(t))
