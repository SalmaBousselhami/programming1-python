patients_original = ["Amina", "Peter", "Grace", "John", "Maria"]
patients_current = ["Amina", "John", "Maria", "Grace", "Peter"]

peter = patients_current.pop()
patients_current.insert(1, peter)

grace = patients_current.pop()
patients_current.insert(2, grace)

#print(patients_current)
print(*patients_current)  #bach ntb3o koulchi f ligne whda