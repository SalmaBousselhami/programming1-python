# responses = {}
# polling_active = True

# # Counter ديال عدد الأشخاص
# count = 0 # counter for persons 

# print("=== Abolitionist Support Survey ===")
# print("Gathering testimonies of support for abolition...\n")


# while polling_active and count < 3:
#     count += 1

#     # ❌ ملاحظة الأستاذ:
#     # هاد list ثابتة ولكن موجودة داخل while
#     # وبالتالي Python كتعيد إنشاءها فكل iteration
#     supporter_responses = [
#         ("William Wilberforce", "Testimony from William"), #tuple fiha value value value ...
#         ("Thomas Clarkson", "Testimony from Thomas"),
#         ("Harriet Beecher", "Every person deserves freedom!")
#     ]

#     # count كيبدا من 1
#     # و index كيبدا من 0
#     # لذلك كنستعملو count - 1
#     #
#     # كنجيبو tuple وكنفكوها:
#     # name = العنصر الأول
#     # response = العنصر الثاني
#     name, response = supporter_responses[count - 1]

#     # كنضيفوها للـ dictionary
#     responses[name] = response

#     print(f"Recorded testimony from {name}")

#     # ❌ الأستاذ كيقول هاد الشرط redundant
#     # حيث while أصلاً فيها count < 3
#     if count >= 3:
#         polling_active = False


# print("\n=== Recorded Testimonies ===")

# for name, testimony in responses.items():

#     # ❌ جوج print منفصلين
#     print(f"\n{name}:")
#     print(f" '{testimony}'")

#Mit Verbesserungen:
# --------------------------------------------------
# supporter_responses خارج while
# حيت هادي static list وما كتتبدلش فكل iteration
# --------------------------------------------------

supporter_responses = [
    ("William Wilberforce", "God Almighty has set before me two great objects..."), #value, value...
    ("Thomas Clarkson", "Slavery is a moral evil that must cease..."),
    ("Harriet Beecher", "Every person deserves freedom!")
]

# --------------------------------------------------
# Guard: كنشوفو واش supporter_responses فارغة
# إلا كانت فارغة، ما نكملوش processing
# قبل processing كنشوفو واش list فارغة
# --------------------------------------------------

if not supporter_responses:
    print("No supporter responses available.")

else:

    # --------------------------------------------------
    # responses = list of dictionaries
    # كل dictionary غادي تحتوي name و testimony
    # --------------------------------------------------

    responses = []

    # count كيبدا من 0
    # باش ما نحتاجوش count - 1
    count = 0

    print("=== Abolitionist Support Survey ===")
    print("Gathering testimonies of support for abolition...\n")


    # --------------------------------------------------
    # ما بقيناش محتاجين polling_active
    # count < 3 كافية باش توقف while
    # --------------------------------------------------

    while count < 3:

        # count هو نفس index:
        # count = 0 → index 0
        # count = 1 → index 1
        # count = 2 → index 2
        #
        # كنجيبو tuple ونفكوها إلى:
        # name و response
        name, response = supporter_responses[count]


        # كنضيفو المعلومات كـ dictionary داخل responses
        responses.append({
            "name": name,
            "testimony": response
        })


        print(f"Recorded testimony from {name}")


        # كنزيدو count فآخر iteration
        count += 1


    print("\n=== Recorded Testimonies ===")


    # --------------------------------------------------
    # responses دابا list of dictionaries
    # لذلك كل response هي dictionary وحدة
    # --------------------------------------------------

    for response in responses:

        name = response["name"]
        testimony = response["testimony"]

        # بدل جوج print، الأستاذ اقترح print وحدة
        print(f"\n{name}:\n'{testimony}'")