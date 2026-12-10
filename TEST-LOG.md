# Rogue AI Test Log

## Team Information

- Team name:
- Team members:
- Driver:
- Logic Checker:
- Test Engineer:
- Reporter:

## Required Boundary Predictions

Complete these predictions before running the program.

| Test | Temperature | Battery | Security | Predicted messages | Actual messages | Match? |
|---|---:|---:|---|---|---|---|
| A | 99 | 19 | safe | Temperature Normal, LOW POWER, System Secure | Temperature Normal, LOW POWER, System Secure | Yes |
| B | 100 | 20 | danger | WARNING SYSTEM OVERHEATING, Power Normal, SHUTDOWN REQUIRED | WARNING SYSTEM OVERHEATING, Power Normal, SHUTDOWN REQUIRED | Yes |
| C | 101 | 21 | DANGER | WARNING SYSTEM OVERHEATING, Power Normal, SHUTDOWN REQUIRED | WARNING SYSTEM OVERHEATING, Power Normal, SHUTDOWN REQUIRED | Yes |

## AI-Assisted Tests

Ask the course AI assistant for one test at a time. Predict before running.

| Test | Temperature | Battery | Security | Team prediction | Actual result | What we learned |
|---|---:|---:|---|---|---|---|
| 1 | 0	 | 0 | Danger | Temperature Normal, LOW POWER, SHUTDOWN REQUIRED | Temperature Normal, LOW POWER, SHUTDOWN REQUIRED | Mixed capitals like "Danger" still match because of .lower() |
| 2 | 150 | 100 | safe |WARNING SYSTEM OVERHEATING, Power Normal, System Secure  | WARNING SYSTEM OVERHEATING, Power Normal, System Secure | Values far above the boundary still work correctly |
| 3 | 100 | 19 | hacked | WARNING SYSTEM OVERHEATING, LOW POWER, System Secure | WARNING SYSTEM OVERHEATING, LOW POWER, System Secure | Any word other than "danger" counts as secure, so the program only checks for one exact word |

## Random AI Safety Scenario

- Random temperature: 110
- Random battery: 15
- Random security status: Danger
- Copilot's simulated program results: WARNING SYSTEM OVERHEATING, LOW POWER, SHUTDOWN REQUIRED
- Did the logic pass this scenario? yes
- Temperature safety advice: reduce use and time to cool down
- Power safety advice: someone needs to connect a charger because battery is low
- Privacy/security advice: stop using it and never share passwords or private info
- Funny scenario message: 
- What we learned: The higher the temperature and lower the battery means danger forsure.

## Instructor Mystery Test

- Temperature:
- Battery:
- Security:
- Our prediction:
- Actual result:
- Did it match? Explain:

## Debugging Record

- What did not work or almost caused a problem? Typing "DANGER" in capital letters would not have matched "danger," so the program would have wrongly said "System Secure."
- What hint did the instructor or AI assistant provide? The AI assistant pointed out that == is case-sensitive and suggested converting the input to lowercase.
- What change did the team make? We added .lower() to the security input.
- Why did that change work? .lower() turns any input into lowercase letters, so "DANGER," "Danger" and "danger" all match "danger."
