animal = "  cHaNcHiTo FeLiZ  "
print(animal.upper())
print(animal.lower())
print(animal.capitalize())

# combinado
print(animal.strip().capitalize())

print(animal.title())
print(animal.strip())
print(animal.lstrip())
print(animal.rstrip())
print(animal.find("HaN"))
print(animal.find("han"))
print(animal.replace("iTo", "a"))
print("Fe" in animal)
print("chi" not in animal)

# con números
animal2 = "pollo21"
print(animal2.replace("21", "22"))
