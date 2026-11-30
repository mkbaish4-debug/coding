# Antigravity Workspace Rules — Computer Science Study

## Identity
This workspace is used for learning C, C++, and Python. The user is a student following Bro Code courses.

## Language & Toolchain

| Language | Compiler/Interpreter | Formatter |
|----------|---------------------|-----------|
| C        | `gcc` (MinGW-W64 15.2.0 at `C:\mingw64\bin\gcc.exe`) | `clang-format` — config at workspace root `.clang-format` |
| C++      | `g++` (MinGW-W64 15.2.0 at `C:\mingw64\bin\g++.exe`) | `clang-format` — config at workspace root `.clang-format` |
| Python   | `C:/Program Files/Python312/python.exe` (Python 3.12) | `black` — config at workspace root `pyproject.toml` |

Formatter binaries are at: `C:\Program Files\Python312\Scripts\`
- `black.exe` — Python formatter
- `autopep8.exe` — Python PEP 8 fixer
- `clang-format.exe` — C/C++ formatter

## Run Button Behavior (Play / "run this" / "execute")

When the user clicks **Run** or says "run", "execute", "test this", use these exact PowerShell commands. They clear the terminal first for a clean output!

### Python (`.py`)
```powershell
clear ; Stop-Process -Name python -ErrorAction SilentlyContinue; Start-Sleep -Milliseconds 200; & 'C:/Program Files/Python312/python.exe' "<ABSOLUTE_PATH_TO_FILE>"
```

### C (`.c`)
```powershell
clear ; cd "<FILE_DIRECTORY>" ; Stop-Process -Name aout -ErrorAction SilentlyContinue; Start-Sleep -Milliseconds 200; gcc -Wall "<FILENAME.c>" -o aout ; if ($?) { & ./aout.exe }
```

### C++ (`.cpp`)
```powershell
clear ; cd "<FILE_DIRECTORY>" ; Stop-Process -Name aout -ErrorAction SilentlyContinue; Start-Sleep -Milliseconds 200; g++ -Wall -std=c++17 "<FILENAME.cpp>" -o aout ; if ($?) { & ./aout.exe }
```

**Important**: Always quote paths because the workspace path contains spaces (`00-system A`, `C language`).

## Formatting Commands

### Format Python file
```powershell
& "C:\Users\mayan\AppData\Local\Python\pythoncore-3.14-64\Scripts\black.exe" "<file.py>"
```

### Format C or C++ file
```powershell
& "C:\Users\mayan\AppData\Local\Python\pythoncore-3.14-64\Scripts\clang-format.exe" -i "<file.c or file.cpp>"
```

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

