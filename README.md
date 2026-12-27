# Algebra 🧮

![Algebra: learn, practice and build, shown with books, a quiz robot and building blocks](docs/assets/banner.svg)

[![CI](https://github.com/yashvardhansingh442-dev/Algebra/actions/workflows/ci.yml/badge.svg)](https://github.com/yashvardhansingh442-dev/Algebra/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Runtime dependencies](https://img.shields.io/badge/runtime%20dependencies-0-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Learn algebra. Then let your terminal test you.

This repository has three parts:

1. **A course.** Six modules in plain language.
2. **A quiz.** Random problems, exact answers, and the solution steps.
3. **A future engine.** It will do symbolic math. It does not exist yet.

The quiz does not use floats to check your typed answers. It uses exact fractions.

## Contents

- [Start in one minute](#start-in-one-minute)
- [Play the quiz](#play-the-quiz)
- [Take the course](#take-the-course)
- [Use the code](#use-the-code)
- [How it works](#how-it-works)
- [Find your way around](#find-your-way-around)
- [Develop](#develop)
- [Fix problems](#fix-problems)
- [Know the limits](#know-the-limits)
- [Roadmap](#roadmap)
- [Contribute](#contribute)

## Start in one minute

You need Python 3.10 or newer, and Git.

1. Get the code.

```bash
git clone https://github.com/yashvardhansingh442-dev/Algebra.git
cd Algebra
```

2. Make a virtual environment. This keeps the project packages in one place.

```bash
python -m venv .venv
```

3. Activate the environment. Use the command for your system.

```powershell
.venv\Scripts\Activate.ps1        # Windows PowerShell
```

```bash
source .venv/bin/activate         # macOS or Linux
```

4. Install the project.

```bash
python -m pip install -e .
```

5. Start the quiz.

```bash
algebra
```

## Play the quiz

A round looks like this:

```text
Q1. Solve: 6 + 6 × 2
Your answer (or 'q' to quit): 24
❌ Not quite. Correct answer: 18
   Working:
     Multiplication comes before addition: 6 × 2 = 12
     Now add: 6 + 12 = 18
```

You added first. Everybody does it one time. 😄

Select your topic and level:

```bash
algebra --topic linear-equations --difficulty hard --count 10
```

| Option | Values | Default |
|---|---|---|
| `--topic` | `foundations`, `linear-equations` | `foundations` |
| `--difficulty` | `easy`, `medium`, `hard` | `easy` |
| `--count` | 1 or more | `5` |

**Answers.** Type a whole number, a decimal, or a fraction such as `3/4`.

**Exact means exact.** `0.33333` is not equal to `1/3`. Type `1/3`.

**Stop.** Type `q`. The score counts only the problems that you answered.

> **Challenge:** get 10 out of 10 on `hard` linear equations. No calculator.

## Take the course

| # | Module | You learn |
|---|---|---|
| 01 | [Foundations](curriculum/01-foundations/README.md) | Negative numbers, order of operations, variables |
| 02 | [Linear Equations](curriculum/02-linear-equations/README.md) | How to get `x` alone |
| 03 | [Inequalities](curriculum/03-inequalities/README.md) | When to flip the sign |
| 04 | [Functions](curriculum/04-functions/README.md) | `f(x)`, domain, range |
| 05 | [Polynomials](curriculum/05-polynomials/README.md) | How to add and multiply them |
| 06 | [Factoring](curriculum/06-factoring/README.md) | How to break them into parts |

Each module has five files:

| File | Contents |
|---|---|
| `README.md` | The idea |
| `worked-examples.md` | 5 solved examples |
| `practice-problems.md` | 15 problems, easy to hard |
| `solutions.md` | The solutions, with steps |
| `common-mistakes.md` | The traps |

Follow this loop:

1. Read the idea.
2. Do the examples with a pencil.
3. Read the traps.
4. Solve the problems. Do not look at the solutions.
5. Check your work.

## Use the code

```python
from algebra_tools.generator import generate

problem = generate("linear-equations", difficulty="medium", seed=42)

print(problem.prompt)  # the equation
print(problem.check("3/4"))  # True or False
print(problem.answer_display())  # the correct answer
print(problem.solution_text())  # the steps
```

The same seed gives the same problem. This helps you find a bug again.

The generator has its own random object. It does not change the global random state.

To add a topic, read [docs/generator.md](docs/generator.md).

## How it works

The generator builds each equation backwards. It selects the answer first.

```mermaid
flowchart LR
    X["Select x"] --> K["Select a, b, c<br/>(a is not c)"]
    K --> D["Calculate<br/>d = (a - c)x + b"]
    D --> P["Show<br/>ax + b = cx + d"]
```

Thus, each linear equation has exactly one solution.

The design rules are short:

- Use only the Python standard library at run time.
- Use `Fraction` for answers.
- Test the good input and the bad input.
- Make the smallest correct change.
- Do not claim more than the code can do.

## Find your way around

![What is inside: curriculum for lessons, src for the quiz, tools for early ideas](docs/assets/inside.svg)

```text
Algebra/
├── curriculum/            the course
├── src/algebra_tools/
│   ├── generator.py       makes and checks problems
│   ├── cli.py             runs the quiz
│   └── __main__.py        runs "python -m algebra_tools"
├── tests/                 129 tests
├── scripts/               the link checker
├── docs/                  design, roadmap, glossary
├── tools/                 early polynomial prototype
└── pyproject.toml         project settings
```

## Develop

Install the developer tools:

```bash
python -m pip install -e ".[dev]"
```

Run these checks before you push:

```bash
ruff check .                                      # code errors
ruff format --check .                             # code style
mypy                                              # types
pytest --cov --hypothesis-profile=ci              # tests and coverage
python scripts/check_links.py                     # Markdown links
```

GitHub Actions runs the same checks. It runs the tests on Python 3.10, 3.11, and 3.12.

The tests must cover at least 80% of the package.

## Fix problems

| You see | Do this |
|---|---|
| `algebra` is not recognized | Activate the virtual environment. Then install the project. |
| `No module named algebra_tools` | Run `python -m pip install -e .` in the project folder. |
| PowerShell blocks `Activate.ps1` | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`. |
| Git rejects your push | Run `git pull`. Then push again. |

## Know the limits

No surprises. These are the limits today:

- The quiz has 2 topics. The course has 6 modules.
- The quiz has no `--seed` option.
- The symbolic engine does not exist.
- The polynomial prototype has no tests.
- An answer with thousands of digits causes a `ValueError`.
- The link checker does not support links to repeated headings.

## Roadmap

| Phase | Work | Status |
|---|---|---|
| 1 | Repair the code and the course | ✅ Done |
| 2 | Organize the repository | ✅ Done |
| 3 | Build the symbolic engine | ⬜ Not started |
| 4 | Solve an optimization example | ⬜ Not started |
| 5 | Add modules and improve quality | ⬜ Not started |

For the details, read the [roadmap](docs/ROADMAP.md).

## Contribute

You can help, even on your first day:

- Correct a typo.
- Solve a problem again and check the answer.
- Add a practice problem.

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Put one idea in each pull request.

## License

[MIT](LICENSE). Copyright 2026 Yash Vardhan Singh.

---

Now type `algebra`. `x` is waiting. 🕵️

![x is waiting. Now go solve it.](docs/assets/footer.svg)