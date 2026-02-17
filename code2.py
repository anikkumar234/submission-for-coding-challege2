def countSubstrings(s):
    freq = {}
    
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    
    count = 0
    for f in freq.values():
        count += f * (f + 1) // 2
    
    return count


# Example
s = input("Enter string: ")
print("Count:", countSubstrings(s))
