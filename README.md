# ML with LLM

This Python 3.13 project currently contains a [starter notebook](src/main.ipynb) that prints `Hello, World!`. Follow these steps to run it locally.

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

## Clone the repository

1. Install [Git](https://git-scm.com/downloads) and restart VS Code if needed.
2. On the GitHub repository page, choose **Code → HTTPS** and copy the URL.
3. In VS Code, open **View → Command Palette** and select **Git: Clone**.
4. Paste the URL, select a parent folder, and click **Open** when cloning finishes.

## Set up the environment

Open a terminal in the cloned folder containing `pyproject.toml`. Run these commands in order.

```cmd
uv sync --locked --no-install-project --inexact
uv pip install ipykernel
```

uv downloads Python 3.13 if needed and creates `.venv` using the dependencies in `uv.lock`. The first command skips building the Python package because its source directory is missing. The second installs the Jupyter kernel locally.

After pulling updates, repeat the first command. The `--inexact` option keeps the kernel installed.

## Run the notebook

Open `src/main.ipynb`. Click **Select Kernel** in the upper right. Choose **Select Another Kernel** if prompted, then **Python Environments…**. Select the project's **.venv (Python 3.13.x)**. It may be marked **Recommended**. On Windows, the path should end in `.venv\Scripts\python.exe`. On macOS and Linux, look for `.venv/bin/python`.

Click **Run All**. The first cell should display `Hello, World!`.

To check all five packages, run this in a new notebook cell.

```python
import numpy, pandas, matplotlib, sklearn, openai
print("All packages installed successfully")
```

For the original project creation steps, see [README-SETUP.md](README-SETUP.md).
