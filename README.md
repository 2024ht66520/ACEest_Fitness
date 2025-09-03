# ACEest Fitness Flask App

## Overview
This project is a Flask-based fitness tracker web app developed for the ACEest Fitness and Gym DevOps assignment.  
It allows users to log workouts and view them in a simple web interface.

## Features
- Add workouts with duration.
- View logged workouts.
- Simple and lightweight Flask app.

## Setup Instructions

### Run Locally
```bash
# Clone repository
git clone <your-repo-url>
cd ACEest_Fitness_Flask_Project

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows use venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

App will be available at: `http://127.0.0.1:5000/`

### Run Tests
```bash
pytest
```

### Docker Build & Run
```bash
docker build -t aceest_fitness_app .
docker run -p 5000:5000 aceest_fitness_app
```

### GitHub Actions Pipeline
- Runs automatically on every push to `main`.
- Builds the project and runs Pytest tests.
