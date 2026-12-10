# Rogue AI Shutdown Challenge
# Diagnostic program that checks the AI system's temperature, power, and security

# Level 1: Temperature check
temperature = int(input("Enter the system temperature: "))

if temperature >= 100:
    print("WARNING SYSTEM OVERHEATING")
else:
    print("Temperature Normal")

# Level 2: Power check
battery = int(input("Enter the battery percentage: "))

if battery < 20:
    print("LOW POWER")
else:
    print("Power Normal")

# Level 3: Security check
# .lower() converts the input to lowercase so "DANGER" and "danger" both match
security = input("Enter the security status: ").lower()

if security == "danger":
    print("SHUTDOWN REQUIRED")
else:
    print("System Secure")