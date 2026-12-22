# ML with LLM

Train and compare three regression models for Austin house prices in Python 3.13, then use the saved random forest to estimate a home's price.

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

uv downloads Python 3.13 if needed and creates `.venv` using the dependencies in `uv.lock`. The second installs the Jupyter kernel locally.

After pulling updates, repeat the first command. The `--inexact` option keeps the kernel installed.

### Add a missing library

If a library is missing, run `uv add` with its package name from the project root. For example, to install Gradio, run the following command.

```cmd
uv add gradio
```

## Train the model

Download and extract the [Austin housing dataset](https://www.kaggle.com/datasets/ericpierce/austinhousingprices). Create the `house_price_project/data/` folder and place `austinHousingData.csv` inside it.

Open [train_model.ipynb](house_price_project/train_model.ipynb) in VS Code and select the project's `.venv` kernel. Run all cells with `house_price_project/` as the notebook working directory. The notebook compares three models and saves the random forest as `house_price_model.joblib` in that directory. Git ignores both the dataset and the trained model.

## Run an example prediction

After training, run this command from the repository root.

```cmd
uv run --locked python house_price_project/predict.py
```

For the original project creation steps, see [README-SETUP.md](README-SETUP.md).
