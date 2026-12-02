class Solution {
    public boolean hasDuplicate(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            int tempNum = nums[i];
            for (int j = i + 1; j < nums.length; j++) {
                System.out.println("I: " + nums[j]);
                if (tempNum == nums[j]) {
                    return true;
                }
            }
        }
        return false;
    }
}
