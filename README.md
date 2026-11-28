# File Structer 
    .
    ├── .gitignore                   # [REQUIRED - III.3] Exclude Python artifacts (__pycache__, .mypy_cache, venv).
    ├── a_maze_ing.py                # [REQUIRED - IV.2] Main program; this exact filename is mandatory.
    ├── config.txt                   # [REQUIRED - IV.3] Default config must be in repo; filename may differ.
    ├── display
    │   ├── ascii_display.py         # [REQUIRED FEATURE - V] ASCII or MLX display + interactions; filename is our choice.
    │   └── __init__.py              # [OUR DESIGN] Makes display a package; not named in subject.
    ├── LICENSE.md                   # [REQUIRED - VI] Exact name at root; must allow reuse/distribution.
    ├── Makefile                     # [REQUIRED - III.2] install, run, debug, clean, lint, lint-strict.
    ├── mazegen
    │   ├── cell.py                  # [OUR DESIGN] Cell model with N/E/S/W walls; not named in subject.
    │   ├── config_parser.py         # [OUR DESIGN] Parses KEY=VALUE into Config; parsing logic is required.
    │   ├── formatter.py             # [OUR DESIGN] Writes hex maze + entry/exit/path; logic is required.
    │   ├── __init__.py              # [OUR DESIGN] Package init; exposes MazeGenerator.
    │   ├── maze_generator.py        # [REQUIRED LOGIC - VI] Unique MazeGenerator class; filename is our choice.
    │   └── solver.py                # [OUR DESIGN] Shortest path; not named in subject.
    ├── pyproject.toml               # [REQUIRED - VI] Build files for pip package mazegen-* at root; exact filename not fixed.
    ├── README.md                    # [REQUIRED - VII] Root README with mandatory sections.
    ├── tests
    │   ├── test_config_parser.py    # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    │   ├── test_formatter.py        # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    │   ├── test_maze_generator.py   # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    │   └── test_solver.py           # [RECOMMENDED - III.3] Tests not submitted/graded; not mandatory.
    └── tools
        └── README.md                # [NOT IN SUBJECT] Optional notes; maze_analyzer.py is provided, not required to include.

    Legend: [REQUIRED] = named or explicitly required by the subject.
            [REQUIRED LOGIC/FEATURE] = must exist, but filename is our choice.
            [RECOMMENDED] = encouraged, not graded. [OUR DESIGN] = our chosen file structure.
            [NOT IN SUBJECT] = optional / not asked.

    Flow: config.txt -> config_parser.py (Config dataclass) -> maze_generator.py (cells/walls)
          -> solver.py (shortest path) -> formatter.py (output file) -> display/ascii_display.py.



# Resource
- [PEP 257](https://peps.python.org/pep-0257/)


# PEP 257
- PEP 257 is the Python Enhancement Proposal titled "Docstring Conventions". 
- It is the standard set of rules for writing docstrings — the string literal that documents a module, class, function, or method.