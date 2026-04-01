#include <iostream>

using namespace std;

int main() {
    int n;
    cin >> n;

    if (n < 3) {
        cout << "No triplet exists";
        return 0;
    }

    int x;
    int mn1 = 2<<10, mn2=2<<10, mn3= 2<<10;
    int mx1 = -2<<10, mx2 = -2<<10;

    for (int i = 0; i < n; i++) {
        cin >> x;

        if (x <=mn1) {
            mn3 = mn2;
            mn2 = mn1;
            mn1 = x;
        } else if (x <= mn2) {
            mn3 = mn2;
            mn2 = x;
        } else if (x <= mn3) 
            mn3 = x;

        if (x >= mx1) {
            mx2= mx1;
            mx1 = x;
        } else if (x >= mx2) {
            mx2 = x;
        }
    }
    // cout << mn1 << " " << mn2 << " " << mn3 << " " << mx1 << " " << mx2 << endl;
    cout << min(mn1*mn2*mn3, mn1*mx1*mx2);
    return 0;
}