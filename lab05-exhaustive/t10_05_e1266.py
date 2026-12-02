#!/usr/bin/env python3

# https://eolymp.com/problems/1266

# Результат: Перевищено ліміт часу (70%) 70 / 100
# Тож вирішив переписати на C++


# До речі, умова і тестовий набір даних суперечать одне одному:
#
# > Виведіть тривалості вибраних треків у порядку їхнього
# > розташування на компакт-диску одним рядком. Потім у наступному
# > рядку — рядок sum: і суму їх тривалостей.
#
# Зразок виводу і тестовий набір даних потребують лише рядок з сумою



def subsum(arr, bitmask):
    result = 0
    for i in range(len(arr)):
        if bitmask & (1 << i):
            result += arr[i]
    return result


if __name__ == '__main__':
    try:
        while True:
            line = input().split()
            max_sum = int(line[0])
            track_count = int(line[1])
            tracks = [int(i) for i in line[2:]]
            assert 0 <= max_sum <= 200
            assert track_count == len(tracks)
            if max_sum == 0:
                print('sum:0')
            elif sum(tracks) <= max_sum:
                print('sum:' + str(sum(tracks)))
            else:
                best_sum = 0
                for i in range(2**track_count):
                    sum_i = subsum(tracks, i)
                    if best_sum < sum_i <= max_sum:
                        best_sum = sum_i
                        if best_sum == max_sum:
                            break
                print('sum:' + str(best_sum))                
    except EOFError:
        pass
