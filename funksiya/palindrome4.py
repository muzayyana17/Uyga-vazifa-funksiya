def polindrome(s, start=0, end=None):
    if end==None:
        end = len(s)-1
    if start == end or start + 1 == end:
        return s[start]==s[end]
    return s[start]== s[end]and polindrome(s, start+1, end-1)
soz = "kiyik"
print(polindrome(soz))