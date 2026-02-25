#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;

    int a;
    bool p[10000] = {};
    int ans = -1;

    for (int i = 0; i < n; ++i) {
        cin >> a;
        if (p[a]) ans = a;
        else p[a] = true;
        
    }
    
    cout << ans << endl;
    return 0;
}