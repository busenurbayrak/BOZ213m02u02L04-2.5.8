str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

clean_1 = sorted(str_1.replace(" ", "").lower())
clean_2 = sorted(str_2.replace(" ", "").lower())

if len(clean_1) > 0 and clean_1 == clean_2:
    print("Anagram")
else:
    print("Anagram değil...")
