def product_except_self(nums):
    length = len(nums)
    output = [1] * length
    
    prefix = 1
    for i in range(length):
        output[i] = prefix
        prefix *= nums[i]
    
    suffix = 1
    for i in range(length - 1, -1, -1):
        output[i] *= suffix
        suffix *= nums[i]
    
    return output

if __name__ == "__main__":
    nums = [1, 2, 3, 4]
    print(product_except_self(nums))
