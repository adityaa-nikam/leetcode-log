class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: list[str]) -> str:
        target = Counter(c.lower() for c in licensePlate if c.isalpha())
        return min((w for w in words if not (target - Counter(w))), key=len)