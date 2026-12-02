#include <iostream>
#include <vector>

// https://eolymp.com/problems/1266

int my_search(std::vector<int>& arr, int pos, int max_sum) {
    int case1, case2;    
    if (pos < arr.size() && max_sum > 0) {
        if (arr[pos] == max_sum)
            return arr[pos];
        if (arr[pos] > max_sum)
            return my_search(arr, pos+1, max_sum);
        case1 = arr[pos] + my_search(arr, pos+1, max_sum - arr[pos]);
        if (case1 == max_sum)
            return case1;
        case2 = my_search(arr, pos+1, max_sum);
        return (case1 > case2) ? case1 : case2;
    }
    return 0;
}

int main() {
    while (1) {
        int max_sum;
        std::cin >> max_sum;
        if (std::cin.eof())
            return 0;

        int tracks;
        std::cin >> tracks;

        std::vector<int> arr(tracks);
        for (int i = 0; i < tracks; ++i)
            std::cin >> arr[i];

        int sum = 0, best_sum = 0;
        for (int i = 0; i < tracks; ++i)
            sum += arr[i];
        if (sum == 0)
            best_sum = 0;
        else if (sum <= max_sum)
            best_sum = sum;
        else
            best_sum = my_search(arr, 0, max_sum);

        std::cout << "sum:" << best_sum << '\n';
    }
}
