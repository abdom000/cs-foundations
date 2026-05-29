# Expression Parser and ASCII Graph Plotter

## Summary
A C program that tokenizes a mathematical expression, converts it from infix to Reverse Polish Notation (RPN) using the Shunting-Yard algorithm, evaluates the expression for each x-coordinate, and renders a 2D ASCII graph on a 25x80 grid.

## Topics Covered
- C programming (memory management, pointers, enums, structs)
- Lexical analysis / tokenization
- Shunting-Yard algorithm (infix to RPN)
- Recursive descent and stack-based evaluation
- Trigonometric and logarithmic math functions
- ASCII rendering and coordinate mapping

## Workflow
1. Read expression from stdin
2. Tokenize into numbers, variable `x`, operators, functions, and parentheses
3. Convert infix token list to RPN via Shunting-Yard
4. Evaluate the RPN for each x in `[0, 4π]` mapped to 80 columns
5. Plot `y` values as `*` on a 25-row ASCII grid with vertical scaling

## Tools and Languages
- C (C99/C11), compiled with gcc or clang
- math.h (sin, cos, tan, sqrt, log)

## Project Structure
```
p03d20/
  src/
    graph.c    — single-file implementation (531 lines)
```

## Key Learning Points
- Implementing a full expression parser from scratch
- Operator precedence and associativity in the Shunting-Yard algorithm
- Handling unary negation, functions, and nested parentheses
- Mapping continuous functions to discrete grid coordinates
- Robust error handling for division by zero, domain errors, and overflow

## Notes
Compile with `cc src/graph.c -lm -o graph`. Input an expression like `"sin(x)"` or `"x*x"` via stdin. The graph is rendered in a 25-row by 80-column character grid. Supported functions: sin, cos, tan, ctg, sqrt, ln. Variable `x` ranges from 0 to 4π.
