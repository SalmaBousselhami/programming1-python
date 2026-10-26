patients_per_day = [12, 18, 15, 21, 9, 25, 17, 20, 14, 19, 23, 11, 27, 16]

week_one = patients_per_day[0:7:1]
week_two = patients_per_day[7:14:1]
every_sunday = patients_per_day[0:14:7]
last_three_reversed = patients_per_day[13:10:-1]

print(f"Week 1: {week_one}")
print(f"Week 2: {week_two}")
print(f"Every Sunday: {every_sunday}")
print(f"Last three days, reversed: {last_three_reversed}")

print(f"Sum week 1: {sum(week_one):.2f} patients")
print(f"Sum week 2: {sum(week_two):.2f} patients")

print(f"Average week 1: {sum(week_one) / len(week_one):.2f} patients")
print(f"Average week 2: {sum(week_two) / len(week_two):.2f} patients")

for idx, day in enumerate(
    ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
):
    every_day = patients_per_day[idx::7]  # 7 katkhalina nakhdo same day man weeks bzouj , sunday howa lewel 12
    print(f"Average {day}: {sum(every_day) / len(every_day)} patients")  #hna kaykon endna les infos ela had day f two weeks 

print(f"Total: {sum(patients_per_day)} patients")