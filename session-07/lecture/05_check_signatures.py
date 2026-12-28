signatures = ['Thomas', 'Invalid_Entry', 'Harriet', 'BadData', 'William']

# غادي نخزنو فيها غير signatures الصحيحة
prepared_petition_signatures = []

print("Processing valid signatures:")


# كنمشيو على كل signature وحدة بوحدة
for signature in signatures:

    # إلا signature كتبدا بـ "Invalid"
    # أو كتبدا بـ "Bad"
    # كنعتابروها invalid
    if signature.startswith('Invalid') or signature.startswith('Bad'):

        # كنطبعو بلي هاد signature غادي نتجاوزوها
        print(f"  Skipping invalid: {signature}")


        # كتوقف غير هاد iteration الحالية
        # وكتدوز مباشرة لل signature اللي من بعدها
        continue

    print(f"  ✓ Valid signature: {signature}")



    pass

    prepared_petition_signatures.append(signature)

print("\nPrepared petition signatures:", prepared_petition_signatures)