class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen = set()
        for i in range(len(bulbs)):
            if bulbs[i] in seen:
                seen.discard(bulbs[i])

            else:
                seen.add(bulbs[i])

        L = sorted(list(seen))
        
        return L

