
# Loafly Order Processing Pipeline

## Project Description
A Python-based order processing pipeline that reads order data from CSV, transforms it using OOP, and saves orders through an API.

## Project Structure
- config.py: Loads environment variables.
- extract.py: Reads order data from CSV.
- models.py: Contains the Order class.
- transform.py: Handles data transformation.
- load.py: Reusable functions and API retry logic.
- run_pipeline.py: Executes the complete pipeline.

## Setup Instructions

### 1. Clone the repository
git clone <repository-url>

### 2. Navigate to the project folder
cd S04_python_assessment

### 3. Create virtual environment
python -m venv .venv

### 4. Activate virtual environment
.venv\Scripts\activate

### 5. Install dependencies
pip install -r requirements.txt

### 6. Configure environment variables
Add your actual API key in .env.

### 7. Run the pipeline
python run_pipeline.py
