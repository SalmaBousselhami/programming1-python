import random
# random howa module / box fih functions for generating random values.
# Ghadi n7tajoh bach rain ykon random.


# =========================================================
# STARTING VALUES - hadchi 3tah lina prof
# =========================================================

number_of_mosquitoes = 100      # kanbdaw b 100 mosquitoes
number_of_waterholes = 10       # kanbdaw b 10 waterholes

breed_rate = 1.2                # takator / breeding factor
kill_rate = 0.2                 # 20% dyal mosquitoes kaytmouto

waterhole_destroy_rate = 0.5    # 50% dyal waterholes kaytdmro

new_waterholes_per_rain_event = 3
# ila chtat → nzido 3 waterholes

rain_event_probability = 0.6
# probability dyal rain = 60%


# =========================================================
# PREPARATION BEFORE THE LOOP
# =========================================================

history = []
# List khawya.
# Prof ghadi ykhzen fiha result dyal kol nhar:
# (day, number_of_mosquitoes, number_of_waterholes)


max_mosquitoes = number_of_mosquitoes
# F lbedaya, akbar number kan3rfo howa starting value = 100.
# Mn ba3d ghadi n9arno m3ah kol nhar.


max_waterholes = number_of_waterholes
# Nafs lfikra.
# F lbedaya akbar number dyal waterholes howa 10.


# =========================================================
# TODO 1: SIMULATE 356 DAYS
# =========================================================

# Endna repetition for 356 days → kandiro for loop.
# Bghina serie of numbers → kandiro range().
#
# range(1, 357)
# → start = 1
# → stop = 357 (357 ma katdkholch)
# → donc day ghadi ykon: 1, 2, 3, ... 356

for day in range(1, 357):


    # =====================================================
    # TODO 2: CHECK IF IT RAINS
    # =====================================================

    # random.random()
    # → kat3tina random float:
    # 0.0 <= value < 1.0
    #
    # rain_event_probability = 0.6
    #
    # ila random value < 0.6
    # → condition True
    # → f simulation kan3tabro belli chtat

    if random.random() < rain_event_probability:


        # =================================================
        # TODO 3: IF IT RAINS, ADD NEW WATERHOLES
        # =================================================

        number_of_waterholes += new_waterholes_per_rain_event

        # Hadi machi List bach ndiro append().
        # number_of_waterholes howa int / number.
        #
        # += kat3ni:
        #
        # number_of_waterholes =
        # number_of_waterholes + new_waterholes_per_rain_event
        #
        # Example:
        # 10 + 3 = 13


    # =====================================================
    # TODO 4: WATERHOLES AFTER DESTRUCTION
    # =====================================================

    number_of_waterholes = int(
        number_of_waterholes * (1 - waterhole_destroy_rate)
    )

    # waterhole_destroy_rate = 0.5
    #
    # 1 - 0.5 = 0.5
    #
    # Donc kayb9a 50% dyal waterholes.
    #
    # Example:
    # 13 * 0.5 = 6.5
    #
    # int(6.5) = 6
    #
    # int() darori hna hit task bghat whole waterholes.
    # NOTE: int() ma kaydirch rounding.
    # int(6.9) → 6
    #
    # Kandiro update l variable:
    # old number_of_waterholes
    # ↓
    # calculation
    # ↓
    # new number_of_waterholes


    # =====================================================
    # TODO 5: MOSQUITOES AFTER BREEDING
    # =====================================================

    number_of_mosquitoes = int(
        number_of_mosquitoes
        * (breed_rate ** number_of_waterholes)
    )

    # Formula li 3tana prof:
    #
    # number_of_mosquitoes *
    # (breed_rate ** number_of_waterholes)
    #
    # IMPORTANT:
    #
    # *  = multiplication
    # ** = power / exponent
    #
    # Example ila:
    #
    # breed_rate = 1.2
    # number_of_waterholes = 3
    #
    # 1.2 ** 3
    # = 1.2 * 1.2 * 1.2
    # = 1.728
    #
    # Mn ba3d kandrbo had factor
    # f current number of mosquitoes.
    #
    # int() bach number dyal mosquitoes yb9a whole number.


    # =====================================================
    # TODO 6 + TODO 7:
    # MOSQUITOES AFTER KILLING + WHOLE NUMBER
    # =====================================================

    number_of_mosquitoes = int(
        number_of_mosquitoes * (1 - kill_rate)
    )

    # kill_rate = 0.2
    #
    # 1 - 0.2 = 0.8
    #
    # Donc kayb9aw 80% dyal mosquitoes.
    #
    # Example:
    #
    # 172 * 0.8 = 137.6
    # int(137.6) = 137
    #
    # TODO 7 rah deja dernaha:
    # int() sta3mlnaha f updated values.


    # =====================================================
    # STORE THE RESULT OF THIS DAY
    # =====================================================

    history.append(
        (day, number_of_mosquitoes, number_of_waterholes)
    )

    # Hna history hiya List.
    # Donc append() kaynfa3.
    #
    # Kol nhar kanzido tuple:
    #
    # (day, mosquitoes, waterholes)
    #
    # Example:
    # (1, 137, 6)
    #
    # History momkin twli:
    #
    # [
    #     (1, 137, 6),
    #     (2, 158, 3),
    #     ...
    # ]


    # =====================================================
    # TODO 9: KEEP TRACK OF HIGHEST MOSQUITO COUNT
    # =====================================================

    if number_of_mosquitoes > max_mosquitoes:
        max_mosquitoes = number_of_mosquitoes

    # max_mosquitoes b7al "record" 🏆
    #
    # Example:
    #
    # max_mosquitoes = 100
    # current mosquitoes = 137
    #
    # 137 > 100 → True
    #
    # donc:
    # max_mosquitoes = 137
    #
    # Ila nhar akhor current = 120:
    #
    # 120 > 137 → False
    #
    # max_mosquitoes katb9a 137.


    # =====================================================
    # TODO 10: KEEP TRACK OF HIGHEST NUMBER OF WATERHOLES
    # =====================================================

    if number_of_waterholes > max_waterholes:
        max_waterholes = number_of_waterholes

    # Nafs logic dyal max_mosquitoes.
    #
    # Ila current number_of_waterholes
    # akbar mn record li 3ndna:
    #
    # → nupdate max_waterholes.


    # =====================================================
    # TODO 8: PRINT THE RESULT FOR EVERY DAY
    # =====================================================

    print(
        f"Day {day}: "
        f"Mosquitoes: {number_of_mosquitoes}, "
        f"Waterholes: {number_of_waterholes}"
    )

    # day
    # → nhar li hna fih daba
    #
    # number_of_mosquitoes
    # → updated mosquitoes dyal had nhar
    #
    # number_of_waterholes
    # → updated waterholes dyal had nhar
    #
    # Example output:
    #
    # Day 1: Mosquitoes: 137, Waterholes: 6


# =========================================================
# IMPORTANT:
# HNA SALAT FOR LOOP
# =========================================================
#
# Dakchi li jay mn hna lta7t kaytnafad
# ghir MRA W7DA after all 356 days.
# Ma khasouch indentation dyal for.


# =========================================================
# TODO 11: PRINT HIGHEST MOSQUITO COUNT
# =========================================================

print(f"\nHighest mosquito count: {max_mosquitoes}")

# \n
# → new line bach output ykon mratab.


# =========================================================
# TODO 12: PRINT HIGHEST NUMBER OF WATERHOLES
# =========================================================

print(f"Highest number of waterholes: {max_waterholes}")