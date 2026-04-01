# PostgreSQL Introduction – Database Basics & Management

This project demonstrates how to work with a local PostgreSQL database using Python and the `psycopg` library. It covers connecting to the database, basic operations, and efficiently loading data from CSV files using the `COPY` command. It includes both Python scripts for automated data processing and interactive querying, as well as a Jupyter Notebook for exploration.

The project explores:
- **Student Data Management**: Handling a dataset of students with their names, emails, and enrollment dates as a practical example.
- **Efficient Data Loading**: Using the high-performance `COPY` command to import data from `students_20.csv` and `students_30.csv`.
- **Interactive Querying**: A custom script to execute SQL queries directly against the PostgreSQL instance from the terminal.

## 🛠️ Technologies Used
* **Python 3.12**
* **PostgreSQL**: Robust open-source relational database.
* **psycopg (v3)**: Modern PostgreSQL adapter for Python.
* **Anaconda/Conda**: For environment and package management.
* **Jupyter Notebook**: For interactive data exploration.

## ⚙️ Installation & Environment Setup
This project was created using **Anaconda**. To ensure all dependencies (like `psycopg`) are correctly installed and to avoid version conflicts, please use the provided `environment.yml` file to rebuild the virtual environment.

### 1. Rebuild the Environment
Open your terminal or Anaconda Prompt and run:
```bash
conda env create -f environment.yml
```

### 2. Activate the Environment
Once the installation is complete, activate the new environment:
```bash
conda activate postgreSQL_introduction
```

### (Optional) Register the Kernel for Jupyter
If you want to use this environment specifically within a global Jupyter installation, you can register it as a kernel:
```bash
python -m ipykernel install --user --name postgreSQL_introduction --display-name "Python (postgreSQL_introduction)"
```

### 3. Launch the Project
You can run the data loading script:
```bash
python connect_and_load.py
```
Or use the interactive query tool:
```bash
python query_database.py
```
Or explore the database interactively using the Jupyter Notebook:
```bash
jupyter notebook postgreSQL.ipynb
```
