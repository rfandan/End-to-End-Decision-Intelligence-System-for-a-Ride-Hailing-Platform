# End-to-End Decision Intelligence System for a Ride-Hailing Platform

This project implements a professional, modular machine learning pipeline for a ride-hailing decision intelligence system. It covers everything from data ingestion and transformation to model training and deployment.

## 🚀 Getting Started

### Prerequisites
- Python >= 3.12
- [uv](https://docs.astral.sh/uv/) (Modern Python package manager)

### Installation
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd End-to-End-Decision-Intelligence-System-for-a-Ride-Hailing-Platform
   ```

2. Initialize the environment and install dependencies:
   ```bash
   uv sync
   ```

3. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```

## 📂 Project Structure

```text
├── config/             # Configuration files (config.yaml, params.yaml)
├── data/
│   ├── raw/            # Original untouched data (gitignored)
│   └── processed/      # Cleaned data ready for modeling
├── research/           # Jupyter notebooks for EDA and trials
├── src/
│   └── ride_hailing/
│       ├── components/ # Data ingestion, transformation, model training
│       ├── pipeline/   # Training and prediction pipelines
│       ├── entity/     # Data structures and types
│       └── utils/      # Common helper functions
├── app.py              # Application entry point
├── main.py             # Pipeline execution entry point
├── pyproject.toml      # Project metadata and dependencies
└── template.py         # Script for project scaffolding
```

## 🛠️ Tech Stack
- **Environment**: [uv](https://github.com/astral-sh/uv)
- **Modeling**: LightGBM, Scikit-Learn
- **Data**: Pandas, NumPy
- **Tracking**: MLflow (planned)
- **Version Control**: Git & DVC (planned)

## 📝 License
This project is licensed under the terms of the MIT license.