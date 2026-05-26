class Solution:
    def multiply(self, num1: str, num2: str) -> str:  
        if len(num1) == 0 or len(num2) == 0:
            return "0"
        if len(num1) == 1 or len(num2) == 1:
            return str(int(num1) * int(num2))

        
        max_len = max(len(num1), len(num2))
        half_len = max_len // 2 
        num1 = num1.zfill(max_len) 
        num2 = num2.zfill(max_len)

        high1, low1 = num1[:-half_len], num1[-half_len:]
        high2, low2 = num2[:-half_len], num2[-half_len:]
       
        step1 = self.multiply(high1, high2)
        step2 = self.multiply(low1, low2)
        step3 = self.multiply(self.add(high1, low1), self.add(high2, low2))
        step4 = str(int(step3) - int(step1) - int(step2))
        step1_shifted = self.shift_string(step1, 2 * half_len)
        step4_shifted = self.shift_string(step4, half_len)

        product = self.add(step1_shifted, self.add(step4_shifted, step2))

        return str(product)

    def shift_string(self, num: str, shifts: int) -> str:
        shifted = num
        for x in range(shifts):
            shifted = shifted + "0"
        return shifted

    def add(self, num1: str, num2: str) -> str: 
        max_len = max(len(num1), len(num2))
        reversed_num1 = num1[::-1]
        reversed_num2 = num2[::-1]
        carry = 0
        sum = ""
        for i in range(max_len):
            digit1 = reversed_num1[i : i + 1] or "0"
            digit2 = reversed_num2[i : i + 1] or "0"
            digit_sum = int(digit1) + int(digit2) + carry
            carry = 0 if digit_sum < 10 else 1
            sum += str(digit_sum)[-1:]
        if carry:
            sum += str(carry)
        return sum[::-1].lstrip("0") or "0" 
