from itertools import combinations

# So this is a fairly clever brute force method that I'm proud of. We consider 6 and 9 to be equal and then if we can't make certain numbers, we replace the 9s with 6s. Notice in the "all_squares" array we have 19 and 39 instead of 16 and 36.

all_squares = ["01", "04", "09", "19", "25", "39", "49", "94", "81"]

def has_number(dice_pair,number):
    dice_1, dice_2 = dice_pair
    s_1, s_2 = number
    if int(s_1) in dice_1 and int(s_2) in dice_2:
        return True
    elif int(s_2) in dice_1 and int(s_1) in dice_2:
        return True
    else:
        if s_1 == "9":
            s_1 = "6"
        if s_2 == "9":
            s_2 = "6"
        if int(s_1) in dice_1 and int(s_2) in dice_2:
            return True
        elif int(s_2) in dice_1 and int(s_1) in dice_2:
            return True
        else:
            return False

def has_all_squares(dice_pair):
    dice_1, dice_2 = dice_pair
    required = {0,1,2,3,4,5,8}
    combined_dice = set(dice_1) | set(dice_2)
    if required.issubset(combined_dice):
        for i in all_squares:
            if has_number(dice_pair,i):
                continue
            else:
                return False
        return True
    else:
        return False

totals = 0
num_of_dice = 0
for i in combinations(combinations(range(0,10), 6), 2):
    num_of_dice += 1
    if has_all_squares(i):
        totals += 1
print(totals)
print(num_of_dice)