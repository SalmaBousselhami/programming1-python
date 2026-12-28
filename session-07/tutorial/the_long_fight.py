import random

year = 1790
supporters = 1

campaign_active = True #Flag

while campaign_active:  #l7amla
    # time passes
    pass
    year+=1

    # you can win support over time
    supporters += random.randint(5, 20) #randon integer 
    if year == 1801: #Irisch
       supporters += 90
    # war in France distracts Parliament
    if year > 1792 and year < 1803: #war was between 1793 and 1802
       print(f"Year {year}: Parliament is distracted by the war in France.")
       continue
    
    # Randomly simulate how many MPs actually showed up to work that day
    mps_present = random.randint(300, 600)
    needed_to_win = (mps_present // 2) + 1 #integer Division without komma, so we get the majority 
    print(f"Year {year}: {mps_present} MPs present. We need {needed_to_win} votes.")

    
    # Now let's cast our votes! nsewtou
    if supporters >= needed_to_win:
        print(f"SUCCESS! We got {supporters} votes. The Act is passed!")
        campaign_active = False # This acts like a 'break'
    else:
        print(f"Defeat. We only had {supporters} votes. The struggle continues...")
    
    if year > 1810: # Safety value for the loop
        break