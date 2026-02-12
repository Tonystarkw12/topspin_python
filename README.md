# TopSpin Python API Wrapper

Python wrapper for TopSpin NMR software API, enabling programmatic control of pulse sequences.

## Installation

```bash
# Install uv if not already installed
pip install uv

# Create virtual environment
uv venv

# Activate environment (Windows)
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt
```

## Usage

Open a pulse sequence file in TopSpin:

```python
from topspin_api import TopSpinAPI

# Initialize TopSpin API
ts_api = TopSpinAPI(topspin_path="D:/topspin")

# Open a pulse sequence file
ts_api.open_pulse_sequence("path/to/your/sequence.pulse")
```

## Requirements

- TopSpin NMR software installed
- Python 3.8+
- uv package manager

## TopSpin API

This project uses TopSpin's built-in Python API. For more information, refer to TopSpin documentation.
