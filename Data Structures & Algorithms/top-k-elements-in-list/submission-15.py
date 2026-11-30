class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}


        for i in range(len(nums)):
            if nums[i] in freq_map:
                freq_map[nums[i]] += 1
            else:
                freq_map[nums[i]] = 1
        
        # sort dictionary based on value


        sorted_dict = sorted(freq_map.items() ,key = lambda x : x[1], reverse = True)

        res = []
        
        for key, value in sorted_dict[:k]:
            res.append(key)
        return res 
            
            


        
        