class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        lets = {}
        for letter in list(s):
            letters[letter] = letters.get(letter, 0) + 1
        for let in list(t):
            lets[let] = lets.get(let, 0) + 1
        if letters == lets:
            return True
        return False