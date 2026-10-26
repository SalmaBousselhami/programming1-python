
# donations:
# key = smit donor
# value = fin kan baghi lflous dyalo tmchi
donations = {
    'American Red Cross': 'Medical supplies for the clinic',
    'UNICEF': 'Food for children',
    'World Health Org': 'Medical supplies for the clinic',
    'Catholic Charities': 'Food for children',
    'Oxfam': 'Educational programs',
    'Save the Children': 'Educational programs',
    'Global Fund': 'Medical supplies for the clinic',
}

# actual_use:
# key = smit donor
# value = fin tmchat lflous f l7a9i9a
actual_use = {
    'American Red Cross': 'Medical supplies for the clinic',
    'UNICEF': 'Administrative overhead',
    'World Health Org': 'Medical supplies for the clinic',
    'Catholic Charities': 'Food for children',
    'Oxfam': 'Administrative overhead',
    'Save the Children': 'Educational programs',
    'Global Fund': 'Building renovation project',
}


# =========================
# 1. PRINT DONATION INTENTIONS
# =========================

print("=" * 60)
print("DONATION INTENTIONS:")
print("=" * 60)

# .items() kat3tina key + value
# donor = smit donor
# intention = chno kan baghi lflous tsta3mel fih
for donor, intention in donations.items():
    print(f"{donor}: {intention}")


# =========================
# 2. CHECK FOR MISUSE
# =========================

print("\n" + "=" * 60)
print("MISUSE DETECTION:")
print("=" * 60)

# Kandouzo 3la kol donor
# w kanjibo intention dyalo
for donor, intention in donations.items():

    actual = actual_use[donor] #katjib value 

    # Ila intention ma hiyach actual use
    # donc kayn misuse
    if intention != actual:
        print(f"⚠️ MISUSE DETECTED - {donor}")
        print(f"   Intended: {intention}")
        print(f"   Actual:   {actual}")

    # Ila intention == actual
    # donc kolchi mzyan
    else:
        print(f"✓ OK - {donor}")


# =========================
# 3. FIND MISUSED PURPOSES
# =========================

print("\n" + "=" * 60)
print("PURPOSES WITH MISUSE:")
print("=" * 60)

# Hna ghadi njm3o ga3 purposes li intention dyalhom ma tmatchatch m3a actual use
misused_purposes = []

# .keys() kat3tina ghir donors
for donor in donations.keys():
    if donations[donor] != actual_use[donor]:

        # kanzido intended purpose l list
        misused_purposes.append(donations[donor])


# Daba misused_purposes t9dar tkoun b7al:
# ["Food for children",
#  "Educational programs",
#  "Medical supplies for the clinic"]


print("Purposes that were misused:")

# set() kat7ayed duplicates
# yani kol purpose ghadi ydouz 3liha loop mara wa7da
for purpose in set(misused_purposes): #its a list 

    # .count(purpose)
    # kat7seb ch7al mn mara had purpose kayna f list
    count = misused_purposes.count(purpose)

    print(f" • {purpose} (misused {count} time(s))")


# =========================
# 4. UNIQUE PURPOSES
# =========================

print("\n" + "=" * 60)
print("SUMMARY - UNIQUE PURPOSES:")
print("=" * 60)


# ---- Intended uses ----

print("\nIntended uses:")

# donations.values()
# katjib ga3 intended purposes

# sorted(...)
# kayrtebhom alphabetically
for purpose in sorted(set(donations.values())):
    print(f" • {purpose}")


# ---- Actual uses ----

print("\nActual uses:")

# actual_use.values()
# katjib ga3 actual purposes

# set()
# kay7ayed duplicates

# sorted()
# kayrtebhom alphabetically
for purpose in sorted(set(actual_use.values())):
    print(f" • {purpose}")


# =========================
# ADDITIONAL ANALYSIS
# =========================

# Hadi ziyada darha Dozent:
# bgha y3ref ch7al mn donor t2attar b misuse

print("\n" + "=" * 60)
print("IMPACT SUMMARY:")
print("=" * 60)

# List khawya bach njm3o fiha donors
# li lflous dyalhom ma tmchatch l purpose li bghaw
misused_donors = []

for donor in donations.keys():

    # Kan9arno intended use m3a actual use
    if donations[donor] != actual_use[donor]:

        # Ila mkhtalfin
        # kanzido smit donor l list
        misused_donors.append(donor)


# len(donations)
# kat7seb ch7al 3ndna mn donor kamlin
print(f"Total donors: {len(donations)}")


# len(misused_donors)
# kat7seb ch7al mn donor t2attar b misuse
print(f"Donors affected by misuse: {len(misused_donors)}")


# Percentage:
# affected donors / total donors * 100
#
# :.1f
# katkhli result b ra9m wa7ed mor virgule
# exemple: 42.9%
print(
    f"Misuse percentage: "
    f"{(len(misused_donors) / len(donations)) * 100:.1f}%"
)


print("\nAffected donors:")

for donor in misused_donors:
    print(f" • {donor}")