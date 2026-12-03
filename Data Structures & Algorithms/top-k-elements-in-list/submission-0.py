class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in nums:
            count[i] = count.get(i,0) + 1
        
        buckets = [[] for i in range(len(nums)+1)]
        
        for num,c in count.items():
            buckets[c].append(num)
        
        result = []
        
        for j in range(len(buckets) -1 , 0, -1):
            for num in buckets[j]:
                result.append(num)
                if len(result) == k:
                    return result

