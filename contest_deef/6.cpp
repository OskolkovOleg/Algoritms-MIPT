


#include <iostream>
#include <vector>
#include <algorithm>
#include <unordered_map>
using namespace std;

int main() {
    // Префы на [)

    int n;
    cin >> n;

    vector<int> arr(n);
    for (int i = 0; i<n; i++) {
        cin >> arr[i];
    }
    for (int i = 0; i<n; i++) {
        int x;
        cin >> x;
        arr[i] -= x;
    }

    vector<int> preff(n+1, 0);
    for (int i = 0; i<n; i++) {
        preff[i+1] = preff[i]+arr[i];
    }
    //#НУжно найти r-l=0
    // int ans = 0;
    // for (int i = 0; i<n+1; i++) {
    // // cout << preff[i]<<" ";
    //    // binary_search(preff.begin(), preff.end(), preff[i]);
    // }

    unordered_map<int, int> pr_m;
    int ans = 0;

    for (int i = 0; i < n+1; i++) {
        if (pr_m.count(preff[i]))
            ans = max(ans, i - pr_m[preff[i]]);
        else pr_m[preff[i]] = i;

    }
    cout << ans;
    return 0;
}