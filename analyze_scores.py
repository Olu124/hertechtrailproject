import csv
import statistics

# Read data from CSV
input_file = 'scores.csv'
output_file = 'score_statistics.csv'

names = []
math_scores = []
science_scores = []
english_scores = []

with open(input_file, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        names.append(row['Name'])
        math_scores.append(int(row['Math']))
        science_scores.append(int(row['Science']))
        english_scores.append(int(row['English']))

# Calculate statistics
stats = {
    'Subject': ['Math', 'Science', 'English'],
    'Average': [
        round(statistics.mean(math_scores), 2),
        round(statistics.mean(science_scores), 2),
        round(statistics.mean(english_scores), 2)
    ],
    'Max': [
        max(math_scores),
        max(science_scores),
        max(english_scores)
    ],
    'Min': [
        min(math_scores),
        min(science_scores),
        min(english_scores)
    ]
}

# Write results to output CSV
with open(output_file, 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Subject', 'Average', 'Max', 'Min'])
    for i in range(3):
        writer.writerow([stats['Subject'][i], stats['Average'][i], stats['Max'][i], stats['Min'][i]])

print(f"Statistics saved to {output_file}")