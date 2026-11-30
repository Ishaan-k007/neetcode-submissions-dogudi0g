class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            first_stone = -heapq.heappop(stones)
            second_stone = -heapq.heappop(stones)

            if first_stone > second_stone:
                heapq.heappush(stones, - (first_stone - second_stone))
            elif second_stone > first_stone:
                stones.heappush(second_stone - first_stone)
        
        if stones:
            return -stones[0]
        else:
            return 0
            


        