# Test case 1: High fever with coughing
#  patient_temp = 39.2
# is_coughing = True
# Symbols to copy: 🔴🟡🟢

# Add your logic here, make sure to assign message and recommendation
patients = [
    [39.2, True],     # High fever + coughing
    [38.5, False],    # Moderate fever only
    [37.8, True],     # Coughing only
    [36.5, False]     # Healthy
]

for patient in patients:
    temp, coughing = patient #Multiple Assignment

    if temp >= 39:
        message = "🔴 URGENT - high fever"
        recommendation = "See doctor immediately"

    elif temp >= 38 and coughing:
        message = "🔴 URGENT - possible pneumonia"
        recommendation = "See doctor immediately for respiratory check"

    elif temp >= 38:
        message = "🟡 STANDARD - moderate fever"
        recommendation = "Book appointment"

    elif coughing:
        message = "🟡 STANDARD - cough"
        recommendation = "Hand-over dragees"

    else:
        message = "🟢 HOME - low fever"
        recommendation = "Rest and hydrate"

    print(f"Temperature: {temp}°C, Coughing: {coughing}")
    print(f"{message}")
    print(f"Recommendation: {recommendation}\n")