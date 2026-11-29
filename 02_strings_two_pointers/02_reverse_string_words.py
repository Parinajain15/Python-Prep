# slicing
#def reverse_words(s):
 #   words = s.split()
  #  return " ".join(words[::-1])
#print(reverse_words("Tech Mahindra Digital Catalyst"))  # Catalyst Digital Mahindra Tech

# two pointers
def reverse_word(s):
    lit = s.split()
    start = 0
    end = len(lit) - 1
    while start < end:
        lit[start], lit[end] = lit[end], lit[start]
        start+=1
        end-=1
    return " ".join(lit)
print(reverse_word("  hello   world  "))  

