def palindrom_p(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]

string = input("Enter name: ")
if palindrom_p(string):
    print(f"{string} is a palindromic string")
else:
    print(f"{string} is a not palindromic string")
    