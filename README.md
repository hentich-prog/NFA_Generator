# Regular Expression to NFA Generator

## Overview

This project takes a **regular expression** as input and converts it into a **Non-deterministic Finite Automaton (NFA)**. It was built as an assignment for the *Formal Languages* course, using a top-down recursive-descent parser.

## How it works (high level)

1. The user enters a regular expression, e.g. `(a|b)c`.
2. The program parses it and builds a **derivation tree**, printed in a readable, symmetric text form.
3. From that tree, it **generates an NFA** and writes it out as a standalone, runnable Python file (`nka.py`).
4. Running `nka.py` lets you type in words and check whether each one is **accepted** or **rejected** by the automaton built from the original regular expression.

## Grammar

```
<regular>     ::= <alternative>
<alternative> ::= <sequence> { "|" <sequence> }
<sequence>    ::= <element>
<element>     ::= <symbol> | "{" <regular> "}" | "[" <regular> "]" | "(" <regular> ")"
```

## Supported syntax

- Concatenation of symbols
- Alternation: `a|b`
- Repetition: `{a}` (zero or more), `[a]` (zero or one)
- Grouping: `(a|b)`

## Example

Input: `(a|b)c`

| Word  | Result |
|---|---|
| `ac`  | ✅ Accepted |
| `bc`  | ✅ Accepted |
| `abc` | ❌ Not accepted |
| `c`   | ❌ Not accepted |

## Notes

Formatting the derivation tree symmetrically and handling nested parentheses during recursive descent were the trickiest parts of the implementation.
