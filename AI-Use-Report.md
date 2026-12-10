# CMP 131 – Team AI Use Report

## Team Information

- Team name: Team 1
- Team members:
- Date: 9/24/26

## AI Use

Did your team use an AI tool?

- [x] Yes
- [ ] No

If no, write “No AI tool was used” in the Summary.

## Tool Used

- Tool: Copilot

## Assistance Requested

What did your team ask the AI to help test or explain?

- Response: Do a test run and also some coding like == and also the typos as well.

## Prediction and Testing

Describe one test the AI suggested. What did the team predict before running it?

- Response: The AI suggested testing a temperature of 100, a battery of 19 and a security status of "hacked." Before running it, we predicted the program would display "WARNING SYSTEM OVERHEATING" (because 100 counts as 100 or higher), "LOW POWER" (because 19 is below 20) and "System Secure" (because the program only checks for the word "danger," so any other word, even "hacked," is treated as secure). When we ran it, the results matched our prediction. This test showed us that our security check only recognizes one specific word.

## Evaluation

Did the AI's guidance match the assignment requirements and the program's actual behavior? What did the team accept, change, or reject?

- Response: yes it did mostly, except for the fact that the overheating message is missing a colon after warning, but thats about it. We didn't make any changes to that as we thought it wasn't needed.

## What We Learned

Describe one Python decision-making or testing concept the team understands better.

- Response: We learned how relational operators affect boundary values. For example, >= includes 100 but > would not. We also learned that == is case-sensitive, so we used .lower() so "DANGER" and "danger" would both trigger a shutdown.

## Summary

- Response: AI helped us test the program and correct us on typos. We made sure we understood how each decision in the code works and verified the results by running the program ourselves.
