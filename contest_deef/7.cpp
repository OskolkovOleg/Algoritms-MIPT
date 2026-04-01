


#include <iostream>
#include <vector>
using namespace std;

int main() {
    // Префы на [)

    int n;
    cin >> n;

    vector<int> arr(n);
    for (int i = 0; i<n; i++) {
        cin >> arr[i];
    }

    vector<int> preff(n+1, 0);
    for (int i = 0; i<n; i++) {
        preff[i+1] = max(preff[i], arr[i]);
    }
    vector<int> suff(n+1, 0);
    for (int i = n-1; i>=0; i--) {
        suff[i] = max(suff[i+1], arr[i]);
    }

    int ans = 0;
    for (int i = 0; i< n; i++) {
        ans += min(preff[i+1], suff[i]) - arr[i];
    }

    cout << ans;
    return 0;
}