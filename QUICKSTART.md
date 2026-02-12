# Quick Start Guide

## Setup (5 minutes)

### 1. Install Dependencies

```cmd
# Windows
setup.bat

# Linux/Mac
chmod +x setup.sh && ./setup.sh
```

### 2. Activate Virtual Environment

```cmd
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### 3. Test Installation

```cmd
python test_setup.py
```

## Usage

### Open a Pulse Sequence

```python
from topspin_api import TopSpinAPI

# Initialize
api = TopSpinAPI(topspin_path="D:/topspin")

# Open pulse sequence
api.open_pulse_sequence("D:/topspin/examdata/Cyclosporine/1/pulseprogram")
```

### Command Line

```cmd
python example_pulse_sequence.py D:/topspin/examdata/Cyclosporine/1/pulseprogram
```

## Troubleshooting

**Import Error:** Install TopSpin API
```cmd
uv pip install D:/topspin/python/examples/bruker_nmr_api-*.whl
```

**TopSpin Not Found:** Specify correct path
```python
api = TopSpinAPI(topspin_path="/path/to/your/topspin")
```

## Next Steps

- See `README.md` for full API reference
- See `example_pulse_sequence.py` for more examples
- See `test_setup.py` for testing setup
