# Quntum Campus Energy

A lightweight Python project for monitoring and optimizing campus energy usage. This repository contains a minimal app (`app.py`) to collect, analyze, and export energy data for research or small deployments.

## Features
- Simple data collection and analysis pipeline via `app.py`
- Extensible for sensor integrations and export hooks
- Minimal dependencies for quick setup and testing

## Requirements
- Python 3.8+

## Installation
1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate the environment and install dependencies (if any):

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt  # if you add one
```

## Usage
Run the main application:

```bash
python app.py
```

Customize configuration and data sources inside `app.py` or add a config file as needed.

## Development
- Use the virtual environment for testing and dev work.
- Add unit tests and a `requirements.txt` when introducing dependencies.

## Contributing
1. Fork the repo
2. Create a feature branch
3. Open a pull request with a clear description

## License
Add a license file (e.g., MIT) if you plan to make this open source.

## Contact
For questions or help, open an issue or reach out to the repo maintainer.
