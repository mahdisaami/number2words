from constants import UNDER_20, TENS, ABOVE_100


def number2words(num: int) -> str:

    if num < 20:
        return UNDER_20[num]
    elif num < 100:
        tens = num // 10
        remainder = num % 10
        if remainder == 0:
            return TENS[tens]
        else:
            return f'{TENS[tens]} {UNDER_20[remainder]}'

    pivot = max([key for key in ABOVE_100 if key <= num])
    p1 = number2words(num // pivot)
    p2 = ABOVE_100[pivot]
    if num % pivot == 0:
        return f'{p1} {p2}'
    else:
        return f'{p1} {p2} {number2words(num % pivot)}'


if __name__ == '__main__':

    assert number2words(1) == 'one'
    assert number2words(2) == 'two'
    assert number2words(20) == 'twenty'
    assert number2words(100) == 'one hundred'
    assert number2words(150) == 'one hundred fifty'
    assert number2words(1234) == 'one thousand two hundred thirty four'
    assert number2words(12546) == 'twelve thousand five hundred forty six'
    print("All tests passed.")
