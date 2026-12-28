# هاد هو النص اللي غادي يبان للمستخدم
# {} غادي ندخلو فيها عدد المحاولات attempts
prompt = "\nWilberforce has tried {} time(s) to convince the parliament..." #{} is a placeholder 
prompt += "\nEnter 'give up' if he gives up, or anything else to continue the fight: "

# فالبداية message فارغة
message = ""

# العداد ديال المحاولات كيبدا من 0
attempts = 0

# مادام المستخدم ما كتبش give up
while message != 'give up':

    # كنعوضو {} بقيمة attempts
    # وكنعرضو prompt للمستخدم
    # والجواب ديالو كيتخزن ف message
    message = input(prompt.format(attempts))

    # كنزيدو محاولة وحدة
    attempts += 1

    # إلا المستخدم ما كتبش give up
    if message != 'give up':

        print(f"Attempt {attempts}: Wilberforce speaks passionately against slavery!")

        # إلا وصلنا لـ 5 محاولات أو أكثر
        if attempts >= 5: 
            print("After relentless efforts, the Slave Trade Act of 1807 is passed!")

            # نخرج مباشرة من while
            break

        else:
            print("The parlament rejects the proposal.")    

    # إلا المستخدم كتب give up
    else:
        print("Wilberforce has given up the fight.")

# من بعد ما تسالي while
print(f"Total attempts in Parliament: {attempts}")