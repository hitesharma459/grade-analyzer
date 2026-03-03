"""
Mini Student Grade Analyzer
Author: Hitesh Sharma
Description: Processes student scores, classifies grades,
and generates a formatted performance report.
"""

# ----------------------------
# Task 1 — Process the Scores
# ----------------------------

def process_scores(students):
    """
    Accepts a dictionary:
    { name: [list_of_scores] }

    Returns:
    { name: average_score (rounded to 2 decimal places) }
    """
    
    averages = {}  # Empty dictionary to store results
    
    for name, scores in students.items():
        avg = sum(scores) / len(scores)  # Calculate average
        averages[name] = round(avg, 2)   # Round to 2 decimal places
    
    return averages


# ----------------------------
# Task 2 — Classify the Grades
# ----------------------------

def classify_grades(averages):
    """
    Accepts:
    { name: average_score }

    Returns:
    { name: (average_score, grade) }
    """
    
    # Define grading thresholds (LOCAL variables as required)
    A_THRESHOLD = 90
    B_THRESHOLD = 75
    C_THRESHOLD = 60
    
    classified = {}
    
    for name, avg in averages.items():
        
        if avg >= A_THRESHOLD:
            grade = "A"
        elif avg >= B_THRESHOLD:
            grade = "B"
        elif avg >= C_THRESHOLD:
            grade = "C"
        else:
            grade = "F"
        
        classified[name] = (avg, grade)
    
    return classified


# ----------------------------
# Task 3 — Generate the Report
# ----------------------------

def generate_report(classified, passing_avg=70):
    """
    Accepts:
    { name: (average, grade) }
    Optional passing threshold (default = 70)

    Prints formatted report
    Returns number of passed students
    """
    
    print("===== Student Grade Report =====")
    
    total_students = len(classified)
    passed_count = 0
    
    for name, (avg, grade) in classified.items():
        
        status = "PASS" if avg >= passing_avg else "FAIL"
        
        if status == "PASS":
            passed_count += 1
        
        # Proper formatted alignment
        print(f"{name:<10} | Avg: {avg:>6} | Grade: {grade} | Status: {status}")
    
    failed_count = total_students - passed_count
    
    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {failed_count}")
    
    return passed_count


# ----------------------------
# Main Block
# ----------------------------

if __name__ == "__main__":
    
    # Sample Input Data
    students = {
        "Alice": [85, 88, 86],
        "Bob": [60, 65, 63],
        "Clara": [95, 97, 97]
    }
    
    # Task 1
    averages = process_scores(students)
    
    # Task 2
    classified = classify_grades(averages)
    
    # Task 3
    generate_report(classified)