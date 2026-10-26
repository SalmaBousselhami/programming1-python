# Data
names = ["Maria", "João", "Ana", "Carlos", "Fatima", "Pedro"] #jede Person hat das gleich index bei allen infos 
ages = [24, 16, 19, 17, 31, 15]
positions = ["front", "back", "front", "back", "front", "back"]
has_costume = [True, True, False, True, True, True] #booleans


print("=" * 70)
print("VAI-VAI REHEARSAL CHECK")
print("=" * 70)

# --------------------------------------------------
# Task 1: Validate front dancers
# Check if front dancers are at least 18
# --------------------------------------------------

print("\n📋 FRONT DANCER VALIDATION:")
print("-" * 70)

approved_front_dancers = 0

for i in range(len(names)): #wla n9dero aussi nktbou 6 tt simplement #range is a function that gives indexes


    # Check only front dancers
    if positions[i] == "front": 

        # Front dancers must be 18+
        if ages[i] >= 18:
            print(f"✓ {names[i]} (age {ages[i]}) - APPROVED")
            approved_front_dancers += 1

        else:
            print(f"✗ {names[i]} (age {ages[i]}) - TOO YOUNG")

# --------------------------------------------------
# Task 2: Check costumes
# Count costumes and save missing names
# --------------------------------------------------

print("\n👗 COSTUME CHECK:")
print("-" * 70)

missing_costume_names = []
dancers_with_costume = 0

for i in range(len(names)):

    # Count dancers with costume
    if has_costume[i]:
        dancers_with_costume += 1

    # Save names without costume
    else:
        missing_costume_names.append(names[i])  #index f names ajouteh 


print (f"Dancers with costume:{dancers_with_costume}/{len(names)}")

if len(missing_costume_names) > 0:
    print(f"⚠️ Missing costumes: {', '.join(missing_costume_names)}") # Print missing names separated by commas


# --------------------------------------------------
# Task 3: Count positions
# Count front and back dancers
# --------------------------------------------------

print("\n🎭 POSITION BREAKDOWN:")
print("-" * 70)

front_count = 0
back_count = 0

for i in range(len(positions)):

    if positions[i] == "front":
        front_count += 1

    elif positions[i] == "back":
        back_count += 1


print(f"Front dancers: {front_count}")
print(f"Back dancers: {back_count}")


# --------------------------------------------------
# Task 4: Final summary
# Check if the whole group is ready
# --------------------------------------------------

print("\n" + "=" * 70)
print("FINAL SUMMARY REPORT")
print("=" * 70)


# Total number of dancers
total_dancers = len(names)

# True only if everyone has a costume
all_have_costume = dancers_with_costume == total_dancers #man task 2 using Boolean 


print(f"Total dancers: {total_dancers}")
print(f"Approved front dancers: {approved_front_dancers}/{front_count}")
print(f"Dancers with costume:{dancers_with_costume}/{total_dancers}")
print(f"Positions: {front_count} front | {back_count} back")


# Show costume warning
if len(missing_costume_names) > 0:
    print(f"\n⚠️ ACTION NEEDED: {len(missing_costume_names)} dancer(s) need costume!")


# Group is ready only if both conditions are True
if approved_front_dancers == front_count and all_have_costume:
    print("\n✨ READY FOR CARNIVAL! ✨")

else:
    print("\n⚠️ ISSUES TO RESOLVE before Carnival")


print("=" * 70)