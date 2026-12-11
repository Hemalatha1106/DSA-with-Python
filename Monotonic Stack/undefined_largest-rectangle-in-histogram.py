"""
LeetCode undefined: Largest Rectangle in Histogram
URL: https://leetcode.com/problems/largest-rectangle-in-histogram/
Difficulty: Hard
Category: Array, Stack, Monotonic Stack, Range Minimum/Maximum Query

Approach:
The algorithm uses a monotonic increasing stack to find the next smaller and previous smaller elements for each bar in the histogram.

Key Observation:
By maintaining a stack of indices with increasing heights, the algorithm computes the left and right boundaries for the maximum possible rectangle of each bar in a single pass.

Complexity:
- Time Complexity: O(N) (Each element is pushed and popped from the stack at most once, and the boundaries and areas are computed in linear time over two passes.)
- Space Complexity: O(N) (Extra space is used by the stack, the previous smaller array, and the next smaller array, each of size proportional to the input length.)
"""

# --- LEETVAULT CODE START ---
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        res=0
        nxt=[len(heights)]*len(heights)
        prev=[-1]*len(heights)
        st=[]
        for i in range(len(heights)):
            while st and heights[st[-1]]>heights[i]:
                ind=st.pop()
                nxt[ind]=i
            if st:
                prev[i]=st[-1] 
            st.append(i)       
        for i in range(len(heights)):
            # n=i+1
            # while n<len(heights) and heights[n]>=heights[i]:
            #     n+=1
            # p=i-1
            # while p>=0 and heights[p]>=heights[i]:
            #     p-=1
            h=heights[i]
            w=nxt[i]-prev[i]-1
            res=max(res,h*w)
        return res            