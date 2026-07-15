"""
Assignment 01 - Student Score Analyzer
Minds Invasion AI Internship
Part 1: Plain Python | Part 2: NumPy | Part 3: Bonus
"""

import numpy as np

# ---------------------------------------------------------
# PART 1: Python basics (no NumPy)
# ---------------------------------------------------------

# Store the 10 students' marks in a list
marks = [72, 85, 90, 45, 63, 78, 91, 56, 88, 67]

def grade(score):
    """Return letter grade based on score thresholds."""
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"

print("---- Part 1: Scores and Grades ----")
# Loop through marks and print each student's score with their grade
for i, score in enumerate(marks, start=1):
    print(f"Student {i}: {score} -> {grade(score)}")

# ---------------------------------------------------------
# PART 2: NumPy - convert and analyze
# ---------------------------------------------------------

# Convert the list into a NumPy array
marks_array = np.array(marks)

# Calculate mean, median, max, min, and standard deviation
mean_score = np.mean(marks_array)
median_score = np.median(marks_array)
max_score = np.max(marks_array)
min_score = np.min(marks_array)
std_dev = np.std(marks_array)

print("\n---- Part 2: NumPy Analysis ----")
print(f"Mean: {mean_score:.2f}")
print(f"Median: {median_score}")
print(f"Max: {max_score}")
print(f"Min: {min_score}")
print(f"Standard Deviation: {std_dev:.2f}")

# Count students who scored above the class average
above_avg_count = np.sum(marks_array > mean_score)
print(f"Students scoring above average: {above_avg_count}")

# Boolean masking (no loop) to print only "A" grade scores (>=85)
a_grade_scores = marks_array[marks_array >= 85]
print(f"A-grade scores (>=85): {a_grade_scores}")

# ---------------------------------------------------------
# PART 3: Bonus - add 5 more students and re-run analysis
# ---------------------------------------------------------

# Extra scores chosen for variety (covers A, B, C, F ranges)
extra_scores = [95, 42, 74, 68, 89]
all_marks = marks + extra_scores
all_marks_array = np.array(all_marks)

print("\n---- Part 3: Bonus - Extended Analysis (15 students) ----")
print(f"Mean: {np.mean(all_marks_array):.2f}")
print(f"Median: {np.median(all_marks_array)}")
print(f"Max: {np.max(all_marks_array)}")
print(f"Min: {np.min(all_marks_array)}")
print(f"Standard Deviation: {np.std(all_marks_array):.2f}")

# Count how many students fall in each grade category
grade_counts = {"A": 0, "B": 0, "C": 0, "F": 0}
for score in all_marks:
    grade_counts[grade(score)] += 1

print(f"Grade distribution: {grade_counts}")

# Find which grade category has the most students
top_grade = max(grade_counts, key=grade_counts.get)
print(f"Grade category with most students: {top_grade} ({grade_counts[top_grade]} students)")