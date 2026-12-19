import itertools

buttons = "[*7] [*5] [bksp] [1->9] [0->2] [9] [7] [oct] [/2]".split(" ")

# Takes a button and a number to apply the button on
def calc(button : str, num : int) -> int:
    if "bksp" in button:
        return int(str(num)[:-1] if len(str(num)) > 1 else "0")
    elif "oct" in button:
        if num >= 4096:
            return num
        return int(oct(num)[2:])
    elif "*" in button:
        ans = int(button[2:-1]) * num
        return ans  if ans < 10000 else num
    elif "->" in button:
        return int(str(num).replace(str(button)[1:2], str(button)[4:5]))
    elif "/" in button:
        return num // int(button[2:-1])
    else:
        ans = int(str(num) + button[1:-1])
        return ans if len(str(num)) < 4 else num

generated_nums = {}
total = 0

for perm in itertools.product(buttons, buttons, buttons):
    num = 0
    for button in perm:
        num = calc(button, num)
    if num not in generated_nums:
        total += num
        generated_nums[num] = 1

print(total)
