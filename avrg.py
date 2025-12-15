def calculate_average(nums):
    return sum(nums) / len(nums)

nums = []
while (inp := input()) != "":
    nums.append(float(inp))


avg = sum(nums) / len(nums)
print(f"\nAverage: {avg}")


print("\nBelow average values:")
for n in nums:
    if n < avg:
        print(n)

print("\nAverage values:")
for n in nums:
    if n == avg:
        print(n)

print("\nAbove average values:")
for n in nums:
    if n > avg:
        print(n)
calculate_average(nums)        