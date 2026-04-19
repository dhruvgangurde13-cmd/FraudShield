# Build Instructions

## Prerequisites
- **Build Tool**: Standard Python 3.10+ native runtime
- **Dependencies**: 
  - `sqlmodel` (>=0.0.16)
  - `pytest` (>=8.0.0)
  - `pytest-cov` (>=4.1.0)
  - `Faker` (>=24.0.0)
- **Environment Variables**: None required for Unit 1.
- **System Requirements**: Windows OS, >20MB Disk, 4GB RAM threshold.

## Build Steps

### 1. Configure Environment 
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Verify Build Success
- **Expected Output**: Pip installs without resolution errors. SQLAlchemy layers bind cleanly.
- **Build Artifacts**: 
  - Sub-unit `/core` is accessible natively to PYTHONPATH.
