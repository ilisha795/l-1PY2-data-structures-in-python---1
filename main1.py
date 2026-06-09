teacher = {"name": "Mr.Sharma", "subject": "python", "experience": 5}
print("Teacher Profile: ", teacher)

print("Subject: ", teacher["subject"])

print("Experience: ", teacher["subject"])

teacher["experience"] = 6
teacher["email"] = "mr.sharma@school.com"
teacher.pop("experience")
print("Updated teacher profile: ", teacher)