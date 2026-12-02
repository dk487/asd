#!/usr/bin/env python3

# https://eolymp.com/problems/1266


def subset(arr, bitmask):
    result = []
    for i in range(len(arr)):
        if bitmask & (1 << i):
            result.append(arr[i])
    return result


if __name__ == '__main__':
    try:
        while True:
            line = input().split()
            max_sum = int(line[0])
            track_count = int(line[1])
            tracks = [int(i) for i in line[2:]]
            #tracks = tracks[::-1]
            assert 0 <= max_sum <= 200
            assert track_count == len(tracks)
            if max_sum == 0:
                #print('')
                print('sum:0')
            elif sum(tracks) <= max_sum:
                #print(*tracks)
                print('sum:' + str(sum(tracks)))
            else:
                best_sum = 0
                best_tracks = []
                for i in range(2**track_count):
                    tracks_i = subset(tracks, i)
                    if best_sum < sum(tracks_i) <= max_sum:
                        best_sum = sum(tracks_i)
                        best_tracks = tracks_i
                        if best_sum == max_sum:
                            break
                #print(*best_tracks)
                print('sum:' + str(best_sum))                
    except EOFError:
        pass
