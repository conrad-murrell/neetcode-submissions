class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #max_amount =0
        #for left in range(0,len(heights)-1):
            #for right in range(left+1,len(heights)):
                #width =right-left
                #height=min(heights[right],heights[left])
               #area = width*height
                #if area>max_amount:
                    #max_amount = area
        #return max_amount
        left=0
        right=len(heights)-1
        max_water=0
        area=0
        while left<right:
            area=(min(heights[left],heights[right])*(right-left))
            if area>max_water:
                max_water=area
            if heights[left]<heights[right]:
                left=left+1
            else:
                right=right-1
        return max_water

        




            
            


            







        