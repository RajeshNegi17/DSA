class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        count =result = 0
        for char in s:
            freq[char] = freq.get(char,0) + 1

        for i in freq:
            count += 1
            
        if count <= k:
            return 0
        else:
            d = count - k
        
        freq = sorted(freq.values())
        for i in range(d):
            result += freq[i]
        return result