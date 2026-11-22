def my_max(a, b, c):
    max_val = a
    if b > max_val:
        max_val = b
    elif c >= max_val:
        max_val = c
    return max_val


if __name__ == "__main__":
    nums1 = float(input('请输入第一个数：'))
    nums2 = float(input('请输入第二个数：'))
    nums3 = float(input('请输入第三个数：'))
    result = my_max(nums1, nums2, nums3)
    print(f'三个数中的最大值是：{result}')
