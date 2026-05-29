# Object-Oriented Programming Skills

## Summary
A progressive series of OOP exercises that build a coin-toss analysis system. Starting from a basic class definition and advancing through constructors, nested classes, inheritance, logging, and Telegram API integration.

## Topics Covered
- Class definition and instantiation
- Methods, constructors, and validation
- Nested/inner classes
- Inheritance and method overriding
- Module decomposition and separation of concerns
- Logging and external API integration

## Workflow
Each exercise extends the previous one:
1. Define a class that reads a file (`ex00`)
2. Add a method to the class (`ex01`)
3. Add a constructor with path validation (`ex02`)
4. Nest a helper class for calculations (`ex03`)
5. Introduce inheritance with `Analytics(Calculations)` (`ex04`)
6. Separate into modules with a report template (`ex05`)
7. Add logging, error handling, and Telegram notifications (`ex06`)

## Tools and Languages
- Python 3

## Project Structure
```
oop-skills/
  src/
    ex00/  first_class.py          — class with file reader
    ex01/  first_method.py         — instance method
    ex02/  first_constructor.py    — constructor + validation
    ex03/  first_nest.py           — nested Calculations class
    ex04/  first_child.py          — Analytics inherits Calculations
    ex05/  analytics.py, config.py, make_report.py — modular design
    ex06/  analytics.py, config.py, make_report.py — logging + Telegram
```

## Key Learning Points
- Building class hierarchies from scratch
- Input validation and error handling in constructors
- Separating configuration, logic, and entry points
- Logging best practices and external API calls

## Notes
Exercises reference a `data.csv` input file with header `head,tail` and rows of comma-separated 0/1 pairs. Example: `head,tail\n0,1\n1,0\n0,1`.
