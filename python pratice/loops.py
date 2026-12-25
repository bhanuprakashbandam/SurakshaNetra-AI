# SurakshaNetra - Python Loops

print("Network Assessment Modules")

modules = [
    "Host Discovery",
    "Port Assessment",
    "Service Detection",
    "Risk Analysis",
    "Report Generation"
]

# For Loop
for module in modules:
    print(module)

# While Loop
count = 1

print("\nAssessment Progress:")

while count <= 5:
    print("Step", count)
    count += 1

print("Assessment Steps Completed")