## `

# Python Data Analysis & Statistics Project

A technical assessment focused on web scraping, statistical calculations, and database integration.

## 🚀 Features

The Python script addresses the following technical requirements:

1.  **Data Analysis**: Processes a week's worth of staff dress colors to calculate:
    - **Mean color** (using numeric indexing).
    - **Mode** (Most worn color).
    - **Median color**.
    - **Variance** of the color distribution.
2.  **Probability**: Calculates the mathematical probability of picking "Red" from the dataset.
3.  **Database Integration**: Stores color frequencies in a **PostgreSQL** database using `psycopg2`.
4.  **Number Systems**: Generates random 4-digit binary numbers and converts them to Base 10.
5.  **Fibonacci Sequence**: Calculates the sequence and the sum of the first 50 Fibonacci numbers.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Database:** PostgreSQL
- **Libraries:** \* `statistics`: For mathematical calculations.
  - `collections (Counter)`: For frequency mapping.
  - `psycopg2-binary`: For database connectivity.
  - `random`: For binary number generation.

---

## 📥 Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repository-link>
cd <folder-name>
```

### 2. Install Dependencies

Ensure you have Python installed, then run:

```bash
pip install psycopg2-binary
```

### 3. Database Configuration

Update the `DB_CONFIG` dictionary in the script with your local or hosted PostgreSQL credentials:

```python
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "your_db",
    "user": "your_user",
    "password": "your_password"
}
```

---

## 🏃 Usage

Run the main script to see the output for all questions:

```bash
python main.py
```

---

## 📝 Author

**Chisom Worlu** _Software Engineer_

---
