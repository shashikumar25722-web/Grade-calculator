# Grade Calculator

A simple Python project that accepts marks for multiple subjects and calculates
the total marks, percentage, and grade.

## Objective

Practice:
- Conditional statements
- Arithmetic operations
- Input validation
- Functions
- Avoiding repeated calculations

## Features

- Accepts marks for multiple subjects
- Validates marks from 0 to 100
- Calculates total marks
- Calculates percentage once and reuses the result
- Assigns a grade using clear boundaries
- Includes sample student results
- Includes automated tests
- Includes Docker and Render deployment configuration
- Includes Git rollback evidence

## Grade Criteria

| Percentage | Grade |
|---|---|
| 90-100 | A+ |
| 80-89.99 | A |
| 70-79.99 | B |
| 60-69.99 | C |
| 50-59.99 | D |
| 0-49.99 | F |

## Project Structure

```text
grade-calculator/
├── grade_calculator.py
├── sample_results.py
├── test_grade_calculator.py
├── requirements.txt
├── Dockerfile
├── Procfile
├── render.yaml
├── deployment/
│   ├── DEPLOYMENT.md
│   └── ROLLBACK_EVIDENCE.md
└── README.md
```

## How to Run

Install Python 3.10+.

```bash
python grade_calculator.py
```

Example:

```text
=== Grade Calculator ===
Enter number of subjects: 5
Enter marks for Subject 1 (0-100): 85
Enter marks for Subject 2 (0-100): 78
Enter marks for Subject 3 (0-100): 91
Enter marks for Subject 4 (0-100): 88
Enter marks for Subject 5 (0-100): 80

--- Student Result ---
Total: 422/500
Percentage: 84.40%
Grade: A
```

## Run Sample Results

```bash
python sample_results.py
```

## Run Tests

```bash
pip install -r requirements.txt
pytest
```

## Outcome

The project demonstrates a reusable calculation function, validation of the
allowed marks range, clear grade boundaries, and Git-based deployment/rollback
documentation.

## Free Resources

- Python
- Git
- GitHub
- Pytest
- Docker
- Render free-tier configuration (where available)

## GitHub Submission

After creating a public repository, push this project and submit the public
GitHub repository URL through the internship portal.

## LinkedIn

Share the completed project on LinkedIn with a short description of what was
built, the Python skills practiced, and the public GitHub repository link.
