class Solution(object):
    def calculateScore(self, word, chars, limits):
        """
        :type word: str
        :type chars: str
        :type limits: List[int]
        :rtype: int
        """
        return sum(min(word.count(c), l) for c, l in zip(chars, limits))