# Mother Teresa starts with these items
ledger = {
    'bandages': 50,
    'aspirin': 100,
    'clean water': 20
}

ledger['blankets'] = 5
ledger['bandages'] -= 10

del ledger['aspirin']

#Do we still have antibiotics in stock?

print(f"Antibiotics Availability: {ledger.get('antibiotics', 0) > 0}") # If key is missing, use 0 as stock, dann compare ob es mehr als 0 ==> kat3tina false/true

if ledger.get("clean water", 0) < 30:
    print("Yes, water should be organized.")

print(f"Blankets now: {ledger['blankets']} \nBandages after using: {ledger['bandages']}")