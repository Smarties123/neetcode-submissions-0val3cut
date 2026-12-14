class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        string_dict = {}
        string_list = []
        for string in strs:
            string_sorted = "".join(sorted(string))

            if string_sorted not in string_dict:
                string_dict[string_sorted] = [string]
            else:
                string_dict[string_sorted].append(string)
        
        for lst in string_dict:
            string_list.append(string_dict[lst])
        
        return string_list
