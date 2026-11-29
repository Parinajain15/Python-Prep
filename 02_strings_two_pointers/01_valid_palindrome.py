def is_palindrome(s):
    low = ""
    for char in s:
        if char.isalnum():
            low += char.lower()

    start = 0
    end = len(low) - 1
    while start<end:
        if low[start] != low[end]:
            return False
        start+=1
        end -=1 

    return True
print(is_palindrome("Race car"))
print(is_palindrome("Tech Mahindra"))