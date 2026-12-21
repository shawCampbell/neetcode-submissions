class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def latent(s):
            freq = [0 for i in range(26)]
            for c in s:
                freq[ord(c) - ord('a')] += 1
            return tuple(freq)
        
        anagrams = {}

        for s in strs:  
            latent_rep = latent(s)
            if latent_rep in anagrams:
                anagrams[latent_rep].append(s)
            else:
                anagrams[latent_rep] = [s]

        return list(anagrams.values())