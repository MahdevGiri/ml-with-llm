# How I set up ML with LLM

These are my notes for recreating the project in a new folder. To run an existing clone, follow [README.md](README.md).

## Install the tools

Install [VS Code](https://code.visualstudio.com/) and [uv](https://docs.astral.sh/uv/getting-started/installation/). On Windows, open **PowerShell** and run the following command to install uv.

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Restart VS Code after installing uv. Open **View → Extensions** and install both Microsoft extensions.

- **Python** (`ms-python.python`)
- **Jupyter** (`ms-toolsai.jupyter`)

On Windows, open the dropdown next to **+** in the terminal panel and choose **Command Prompt**. Use Command Prompt for all remaining terminal commands. First, check that uv is available.

```cmd
uv --version
```

## Create the project

1. In VS Code, choose **File → Open Folder** and create an empty folder named `ml-with-llm`.
2. Open that folder and start a new terminal there.
3. Initialize the project with Python 3.13. Skip this command if the folder already contains `pyproject.toml`.

```cmd
uv init --python 3.13
```

uv can download Python automatically. The file `.python-version` records the selected version.

## Install and check the packages

```cmd
uv add numpy pandas matplotlib scikit-learn openai
uv run python -c "import numpy, pandas, matplotlib, sklearn, openai; print('All packages installed successfully')"
```

uv creates `.venv`, records dependencies in `pyproject.toml`, and locks their versions in `uv.lock`.

If I add `test_regression.py` to the project root, I can run it from the terminal. This script isn't in the current repository.

```cmd
uv run python test_regression.py
```

## Create the notebook

Install the kernel in the project environment.

```cmd
uv pip install ipykernel
```

1. In VS Code's Explorer, create a folder named `src`.
2. Open **View → Command Palette** and choose **Create: New Jupyter Notebook**.
3. Save the notebook as `src/main.ipynb`.

Click **Select Kernel** in the upper right. Choose **Select Another Kernel** if prompted, then **Python Environments…**. Select the project's **.venv (Python 3.13.x)**. It may be marked **Recommended**. On Windows, the path should end in `.venv\Scripts\python.exe`. On macOS and Linux, look for `.venv/bin/python`.

Run the first cell with **Shift+Enter**.

```python
print("Hello, World!")
```

To check all five packages, run this in a new notebook cell.

```python
import numpy, pandas, matplotlib, sklearn, openai
print("All packages installed successfully")
```

## Remember what to commit

Keep `.python-version`, `pyproject.toml`, `uv.lock`, the notebook, both READMEs, and `.gitignore` in Git. Leave `.venv` and `.env` out of Git.

The current repository declares a package build in `pyproject.toml` but lacks `src/ml_with_llm`. The basic initialization above recreates the notebook workflow. It won't reproduce that packaging configuration.
