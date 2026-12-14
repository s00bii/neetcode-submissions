class Solution {
    public boolean hasDuplicate(int[] nums) {
        boolean value = false;
        Arrays.sort(nums);
        for (int i = 0; i < nums.length-1; i++){
            if (nums[i] == nums[i+1]){
                value = true;
            }
        }
        return value;
    }
}