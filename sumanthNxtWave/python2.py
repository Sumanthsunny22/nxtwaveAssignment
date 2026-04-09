text = input("Enter a string: ")

unique_string = ""

for ch in text:
    if ch not in unique_string:
        unique_string += ch

print("Unique string:", unique_string)