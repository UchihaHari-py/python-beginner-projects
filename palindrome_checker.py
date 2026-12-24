#palindrome_checker function
def checker(text):
    if text.isalnum() and text==text[::-1]:
        return f"{text} is palindrome"
    else:
        return f"{text} is not palindrome"       
text=input("Enter word:").strip().lower()
#display value returned by the from checker function
print(checker(text))
