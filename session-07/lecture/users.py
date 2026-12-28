unconfirmed_users = ['alice', 'brian', 'candace']

# لائحة فارغة، غادي نحطو فيها users من بعد ما نتأكدو منهم
confirmed_users = []


# مادام unconfirmed_users فيها عناصر
# list فيها عناصر = True
while unconfirmed_users:

    # pop() كتاخذ آخر عنصر من list
    # وكتحيدو منها
    current_user = unconfirmed_users.pop()

    # كنطبعو شكون كنأكدوه دابا
    print(f"Verifying user: {current_user.title()}")

    # كنضيفو user للـ confirmed_users
    confirmed_users.append(current_user)


# منين unconfirmed_users كتولي فارغة
# while كتوقف