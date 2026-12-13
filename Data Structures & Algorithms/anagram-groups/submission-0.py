class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        strs_map = {}
        strs_list = []

        for st in strs:
            st_sorted = "".join(sorted(st))
            if st_sorted not in strs_map:
                strs_map[st_sorted] = [st]
            else:
                strs_map[st_sorted].append(st)
            
        for item in strs_map.values():
            strs_list.append(item)
        
        return strs_list
