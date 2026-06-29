from core.brain import Brain

brain = Brain()

print("\n--- TEST 1: MULTI ---")
print(brain.ask("analyze system performance"))

print("\n--- TEST 2: SINGLE ---")
print(brain.ask("list files"))

print("\n--- TEST 3: CHAT ---")
print(brain.ask("my name is Arsham"))
print(brain.ask("what is my name?"))
