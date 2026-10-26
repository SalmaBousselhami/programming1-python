# Test 3
name = "Ana Santos"
age = 11
willingness_score = 4
requested_support = "medical_check"

# List of available support types
available_support = ['meal', 'shelter_referral', 'medical_check', 'samba_workshop', 'counseling']

# List of people currently barred from the program
barred_people = ['carlos silva', 'joao santos', 'ana pereira']


eligible = age >= 12 and willingness_score >= 5 #hna variabl katakhd boolean true or false 

if name.lower() not in barred_people:
    print(f"{name} is not barred from receiving assistance.")
else:
    print(f"{name} is barred from receiving assistance.")

if eligible:
    print(f"{name} is eligible for the outreach program")
else:
    print(f"{name} is not eligible for the outreach program")

if requested_support in available_support: 
    print(f"{requested_support.title()} is available in our system")
else:
    print(f"{requested_support.title()} is not available in our system")


