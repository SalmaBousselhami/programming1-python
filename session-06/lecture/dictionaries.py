# person = {
#     "name": "Sara",
#     "age": 25
# }

# print(person)

# person["age"] = 30

# print(person)

# ************************
# people = [
#     {"name": "Sara", "age": 25},
#     {"name": "Ali", "age": 17},
#     {"name": "Lina", "age": 30}
# ]

# adults = [p for p in people if p["age"] >= 18]

# print(adults)

# *************************


# person = {
#     "name": "Sara",
#     "age": 25
# }

# for key, value in person.items():
#     print(key, value)


# missionary_assignments = {
#     "sister_agnes": "Home for the Dying",
#     "brother_john": "Children's Home",
#     "sister_mary": "Leprosy Center",
#     "brother_paul": "Home for the Unwanted Children"
# }

# honored_missionaries = ["sister_agnes", "sister_mary"]

# for missionary in missionary_assignments.keys():
#     print(f"Hello {missionary}.")

#     if missionary in honored_missionaries:
#         center = missionary_assignments[missionary]
#         print(f"{missionary}, thank you for your dedication at {center}!")






# person = {
#     "name": "Sara",
#     "age": 25
# }

# print(person.items())
# print(person.keys())
# print(person.values())


# volunteers = []

# for volunteer_number in range(50):
#     new_volunteer = {
#         "id": volunteer_number + 1,
#         "name": "",
#         "center": "Unassigned",
#         "experience": "New",
#         "hours_trained": 0
#     }

#     volunteers.append(new_volunteer)

# # Show first 5 volunteers
# for volunteer in volunteers[:5]:
#     print(volunteer)

# print("Total volunteers:", len(volunteers))


#*****

# Create 50 volunteers
# volunteers = []

# for volunteer_number in range(50):
#     new_volunteer = {
#         "id": volunteer_number + 1,
#         "name": "",
#         "center": "Unassigned",
#         "experience": "New",
#         "hours_trained": 0
#     }

#     volunteers.append(new_volunteer)


# # Names for the first 10 volunteers
# names = [
#     "Aarav",
#     "Vivaan",
#     "Aditya",
#     "Vihaan",
#     "Arjun",
#     "Reyansh",
#     "Muhammad",
#     "Sai",
#     "Name9",
#     "Name10"
# ]


# # Give names to the first 10 volunteers 
# for index, name in enumerate(names):   #wichtig: enumerate(list) kat3ti index + value
#     volunteers[index]["name"] = name #w ya3tih 


# # Train and assign the first 10 volunteers
# for volunteer in volunteers[:10]:

#     if volunteer["experience"] == "New":
#         volunteer["experience"] = "Trained"
#         volunteer["hours_trained"] = 5

#     volunteer["center"] = "Home for the Dying Destitute"


# # Show the first 5 volunteers
# print("Status after training:")

# for volunteer in volunteers[:5]:
#     print(f"{volunteer['name']}: {volunteer['experience']} - {volunteer['center']}" )


#******

# student = {
#     "name": "Sara",
#     "subjects": [
#         "Math",
#         "Python",
#         "English"
#     ]
# }

# for subject in student["subjects"]:
#     print(subject)

#*******

# volunteer = {            #dic 9lbmanha list 
#     "name": "Mother Teresa",
#     "languages": [
#         "Albanian",
#         "Bengali",
#         "Hindi",
#         "English"
#     ],
#     "certifications": [
#         "Medical Training",
#         "Spiritual Leadership",
#         "Community Health"
#     ]
# }

# print(f"Volunteer: {volunteer['name']}\n")

# print("Languages spoken:")
# for language in volunteer["languages"]:
#     print(f"- {language}")

# print("\nCertifications:")
# for cert in volunteer["certifications"]:
#     print(f"- {cert}")

# ******


volunteer_skills = {
    "sister_agnes": "nursing",
    "brother_john": "teaching",
    "sister_mary": "emergency_medical",
    "brother_paul": "construction",
}

print("\nLooking for emergency medical skills...")

for volunteer, skill in volunteer_skills.items(): #item kay3ti fkol loop key and his value 
    print(f" • Checking {volunteer} with skill: {skill}")

    if skill == "emergency_medical": ## hna Python kaychouf wach value dyal skill hya emergency_medical
        print(f" ⚠️ Found emergency medical expert: {volunteer}! Stopping search.")
        break

print("\nSearch completed.")