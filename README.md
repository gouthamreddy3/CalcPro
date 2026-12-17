# CalcPro - Standard Calculator

CalcPro is a standalone Windows desktop calculator built using Python and Tkinter.

## Features

- Addition, subtraction, multiplication, and division
- Decimal calculations
- Percentage calculations
- Parentheses and operator precedence
- Clear (AC) and Delete (DEL)
- Calculation history
- Memory functions (MC, MR, M+, M-)
- Keyboard support
- Error handling
- Offline functionality

## Technology Stack

- Python
- Tkinter
- PyInstaller
- Pytest

## Project Structure

```text
CalcPro/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── ui.py
│   ├── calculator.py
│   ├── validator.py
│   ├── history.py
│   └── memory.py
├── tests/
│   └── test_calculator.py
├── assets/
├── docs/
├── README.md
├── requirements.txt
└── .gitignore
```

## Run Locally

```powershell
python -m app.main
```

## Run Tests

```powershell
python -m pytest -v
```

## Build Windows Executable

```powershell
python -m PyInstaller --noconfirm --clean --onefile --windowed --name CalcPro app/main.py
```

The executable will be generated inside the `dist` folder:

`dist/CalcPro.exe`

## License

MIT License
