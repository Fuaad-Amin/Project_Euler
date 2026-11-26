# While I could just add a number for each word instead of doing the conversion from numbers to letters, I think I was able to keep much more organized here.

ones=["","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"]
tens=["","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety",]

def num_to_word(num):
    if num < 20:
        return ones[num]
    if num >= 20 and num < 100:
        k = num % 10
        return tens[int(num//10)] + num_to_word(k)
    if num >=100 and num <1000:
        k = num % 100
        if k == 0:
            return ones[int(num//100)] + "hundred" + num_to_word(k)
        if k != 0:
            return ones[int(num//100)] + "hundredand" + num_to_word(k)
    if num == 1000:
        return "onethousand"


print(sum(len(num_to_word(n)) for n in range(1, 1001)))
