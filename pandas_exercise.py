import pandas as pd

def header(title): 
    print("")
    print("="*50)
    print(title.center(50))
    print("="*50)

data = {
    "student": ["Alice", "Bob", "Charlie", "Diana", "Eve",
                 "Frank", "Grace", "Henry", "Iris", "Jack"],
    "course": ["Python", "Python", "SQL", "SQL", "Python",
               "SQL", "Python", "SQL", "Python", "SQL"],
    "score": [92, 78, 85, 91, 88, 72, 95, 68, 84, 90],
    "hours_studied": [20, 12, 18, 22, 15, 8, 25, 10, 16, 19],
    "passed": [True, True, True, True, True, False, True, False, True, True],
}

df = pd.DataFrame(data)

print(df) 

print("\n DataFrame Shape:")
print(df.shape)
print("\n DataFrame Types:")
print(df.dtypes)
print("\n Describe Data Frame:")
print(df.describe())
print("\n DataFrame info")
print(df.info())

# Number of students in each course
students_per_course = df.groupby("course")["student"].count()
header("Number of students in each course:")
print(students_per_course)

# Average score per course
avg_score_per_course = df.groupby("course")["score"].mean()
header("Average score per course")
print(avg_score_per_course)

# Top 3 students by score 
top_students = df.nlargest(3, "score") 
header("Top 3 Students:")
print(top_students)

# Average hours studied for students who passed vs. didn't pass
avg_hours_studied = df.groupby("passed")["hours_studied"].mean()
header("Average hours studied for students who passed vs failed:")
print(avg_hours_studied)

# Create a "grade" column: 90+ = "A", 80-89= "B", 70-79= "C", below 70 = "F"
df["grade"] = df["score"].apply(lambda x: "A" if x >=90 else ("B" if x >=80 else ("C" if x >= 70 else "F")))
header("DataFrame with Grades:")
print(df[["student", "course", "score", "grade"]])

# distribution of grades per course
header("Distribution of Grades per Course:")
print(df.groupby("course")["grade"].value_counts().unstack(fill_value=0))

