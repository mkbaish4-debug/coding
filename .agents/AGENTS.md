# Workspace Rules — Computer Science Study

## Identity
This workspace is used for learning C, C++, and Python. The user is a student following Bro Code courses.

## Language & Toolchain

| Language | Compiler/Interpreter |
|----------|----------------------|
| C        | `gcc` on `PATH` |
| C++      | `g++` on `PATH` |
| Python   | `python` on `PATH` (Python 3.12) |

Use the workspace `.venv` for Machine-Learning examples and notebooks. There are no formatter executables or formatter configuration files currently set up in this workspace; check availability with `Get-Command black, clang-format -ErrorAction SilentlyContinue` before using either.

## Run Button Behavior (Play / "run this" / "execute")

When the user clicks **Run** or says "run", "execute", or "test this", use the following PowerShell commands. Do not stop unrelated processes by name.

### Python (`.py`)
```powershell
python "<ABSOLUTE_PATH_TO_FILE>"
```

### C (`.c`)
```powershell
Push-Location "<FILE_DIRECTORY>"; gcc -Wall "<FILENAME.c>" -o aout.exe; if ($LASTEXITCODE -eq 0) { .\aout.exe }; Pop-Location
```

### C++ (`.cpp`)
```powershell
Push-Location "<FILE_DIRECTORY>"; g++ -Wall -std=c++17 "<FILENAME.cpp>" -o aout.exe; if ($LASTEXITCODE -eq 0) { .\aout.exe }; Pop-Location
```

**Important**: Always quote paths because the workspace path contains spaces (`00-system A`, `C language`).

## Code Style Preferences

- **Python**: Follow PEP 8. Descriptive variable names. Comments for non-obvious logic.
- **C/C++**: Clear names, always `return 0` from main, clean `printf`/`cout` output.
- Keep terminal output clean — no debug leftover artifacts.

## General Behavior

- When the user asks a question, explain the concepts and issues clearly instead of directly modifying or writing to their code files, unless they explicitly request an edit.
- When fixing bugs, explain what was wrong in **one concise sentence**.
- When writing new code, match the existing file's style.
- Prefer simple, readable solutions over clever ones — this is a learning environment.
- Do not add unnecessary boilerplate or over-engineer solutions.
- When asked to "run" code, **execute it immediately** — don't just show the command.
- When asked to "format" a file, run the formatter directly without asking for confirmation.

