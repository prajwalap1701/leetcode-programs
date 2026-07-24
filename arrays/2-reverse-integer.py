# Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.

# Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

 

# Example 1:

# Input: x = 123
# Output: 321
# Example 2:

# Input: x = -123
# Output: -321
# Example 3:

# Input: x = 120
# Output: 21

def reverse(x):
    range_int = 2147483647
    neg_range_int = -2147483648
    neg = False
    if (x < 0):
        neg = True
        x *= -1
    num_str = str(x)
    op = num_str[::-1]
    op_int = int(op)

    if (neg):
        op_int *= -1

    if (op_int <= neg_range_int or op_int >= range_int ):
            return 0
    else:
         return op_int
    

    

print(reverse(123))
print(reverse(-123))
print(reverse(1534236469))