from core.brain import Brain

brain = Brain()

print("\n--- RUN MODE ---")
print(brain.ask("run: ls"))

print("\n--- SMART MODE ---")
print(brain.ask("list files in current directory"))

print("\n--- CHAT MODE ---")
print(brain.ask("my name is Arsham"))
print(brain.ask("what is my name?"))
