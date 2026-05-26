class Solution {
    long[] numArray;
    public int numTilings(int n) {
        numArray = new long[n+3];
        numArray[0] = 1;
        numArray[1] = 2;
        numArray[2] = 5;
        return (int)currentNum(3, n);
    }

    private long currentNum(int current, int n) {
        if(current > n){
            return numArray[n-1];
        }
        numArray[current] = ((numArray[current-1] * 2) + numArray[current-3]) % 1000000007;
        return currentNum(current + 1, n);
    }
}