
import random
import statistics
from collections import Counter


# RAW DATA FROM THE HTML PAGE

data = {
    "MONDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "TUESDAY": "ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE",
    "WEDNESDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE",
    "THURSDAY":"BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "FRIDAY":"GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE"
}

all_colors = []
for day_colors in data.values():
    colors = [c.strip() for c in day_colors.split(",")]
    all_colors.extend(colors)
   
color_counts = Counter(all_colors)

# Q1 MEAN COLOR
unique_colors = sorted(color_counts.keys())

color_to_index = {color: i for i, color in enumerate(unique_colors)}

index_to_color = {i: color for color, i in color_to_index.items()}


numeric_values = [color_to_index[c] for c in all_colors]
mean_index = round(statistics.mean(numeric_values))
mean_color = index_to_color[mean_index]

print(f"Q1. Mean color: {mean_color}")

# Q2 MODE COLOR
mode_color = color_counts.most_common(1)[0][0]
mode_count = color_counts.most_common(1)[0][1]
print(f"Q2. Mode(Most worn): {mode_color} worn {mode_count} times")

# Q3 MEDIAN COLOR
sorted_colors= sorted(all_colors)
middle = len(sorted_colors) // 2
median_color = sorted_colors[middle]
print(f"Q3. Median color: {median_color}")

# Q4 VARIRNCE

variance = statistics.variance(numeric_values)
print(f"Varience: {variance:.2f}")

# Q5 PROBABILITY THAT A RANDOM COLOR IS RED

red_count = color_counts.get("RED", 0)
prob_red = red_count/len(all_colors)

print(f"Probability of RED: {red_count}/{len(all_colors)} = {prob_red:.4f}  ({prob_red * 100:.2f}%)")

# Q6. SAVE COLORS AND FREQUENCIES TO POSTGRESQL

def save_to_postgresql(color_counts: Counter):
    try:
        import psycopg2

        DB_CONFIG = {
            "host":     "localhost",
            "port":     5432,
            "database": "postgres",
            "user":     "postgres",
            "password": "YOUR_PASSWORD_HERE",            
        }

        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

                # Create table if it doesn't exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS color_frequency (
                id        SERIAL PRIMARY KEY,
                color     VARCHAR(50) UNIQUE NOT NULL,
                frequency INTEGER NOT NULL
            );
        """)

                # Insert or update each color's frequency
        for color, freq in color_counts.items():
            cursor.execute("""
                INSERT INTO color_frequency (color, frequency)
                VALUES (%s, %s)
                ON CONFLICT (color) DO UPDATE SET frequency = EXCLUDED.frequency;
            """, (color, freq))

        conn.commit()
        cursor.close()
        conn.close()
        print("Q6. Color data saved to PostgreSQL successfully.")

    except ImportError:
        print("Q6. psycopg2 not installed. Run: pip install psycopg2-binary")
    except Exception as e:
        print(f"Q6. PostgreSQL error: {e}")


save_to_postgresql(color_counts)


# Q8. RANDOM 4-DIGIT BINARY NUMBER
binary_digits = [random.choice([0, 1]) for _ in range(4)]
binary_string = "".join(str(d) for d in binary_digits)
base10_value = int(binary_string, 2)

print(f"Random binary number: {binary_string}  IN  Base 10: {base10_value}")


# Q9. SUM OF FIRST 50 FIBONACCI NUMBERS

def fibonacci_sum(n: int) -> tuple[list[int], int]:
    fibs = []
    a, b = 0, 1
    for _ in range(n):
        fibs.append(a)
        a, b = b, a + b
    return fibs, sum(fibs)

fibs, fib_total = fibonacci_sum(50)

print(f"Q9. First 50 Fibonacci numbers: {fibs} Sum = {fib_total}")




