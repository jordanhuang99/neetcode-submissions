class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tupleStrMap = {}
        res = []

        for s in strs:
            # sort and use a tuple as key
            sortedTupleS = tuple(sorted(s))
            tupleStrMap.setdefault(sortedTupleS, []).append(s)
        
        return [values for values in tupleStrMap.values()]