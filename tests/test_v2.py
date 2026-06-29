from core.brain import Brain

brain = Brain()

print("\n========== CHAT ==========\n")
print(brain.ask("Hello"))

print("\n========== TOOL ==========\n")
print(brain.ask("list files"))

print("\n========== MULTI ==========\n")
print(brain.ask("analyze my system"))
