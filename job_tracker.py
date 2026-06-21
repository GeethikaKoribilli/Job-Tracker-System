import json
file = "jobs.json"
try:
    with open(file, "r") as f:
        jobs = json.load(f)
except:
    jobs = []
while True:
    print("\n===== JOB TRACKER SYSTEM =====")
    print("1. Add Job")
    print("2. View All Jobs")
    print("3. Search by Skill")
    print("4. Update Job Status")
    print("5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        company = input("Company Name: ")
        role = input("Role: ")
        skills = input("Skills (comma separated): ")
        skill_list = [s.strip() for s in skills.split(",")]
        job = {
            "company": company,
            "role": role,
            "skills": skill_list,
            "status": "Applied"
        }
        jobs.append(job)
        with open(file, "w") as f:
            json.dump(jobs, f)
        print("Job Added Successfully!")
    elif choice == "2":
        if not jobs:
            print("No jobs found!")
        else:
            for i, job in enumerate(jobs):
                print(f"\nJob ID: {i}")
                print("Company:", job["company"])
                print("Role:", job["role"])
                print("Skills:", job["skills"])
                print("Status:", job["status"])
    elif choice == "3":
        skill = input("Enter skill to search: ").strip()
        found = False
        for job in jobs:
            if skill in job["skills"]:
                found = True
                print("\nCompany:", job["company"])
                print("Role:", job["role"])
                print("Skills:", job["skills"])
                print("Status:", job["status"])
        if not found:
            print("No matching jobs found!")
    elif choice == "4":
        for i, job in enumerate(jobs):
            print(i, job["company"], "-", job["status"])
        idx = int(input("Enter Job ID to update: "))
        if 0 <= idx < len(jobs):
            new_status = input("Enter new status (Applied/Interview/Selected/Rejected): ")
            jobs[idx]["status"] = new_status
            with open(file, "w") as f:
                json.dump(jobs, f)
            print("Status Updated!")
        else:
            print("Invalid Job ID")
    elif choice == "5":
        print("Exiting... Good Luck for Placements 🚀")
        break
    else:
        print("Invalid choice!")
