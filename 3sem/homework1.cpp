#include <iostream>
using namespace std;

int arr[] = { 1, 2, 3, 4, 5, 6, 4};
int alg(int arr[]);

int main() {
    cout << "Ans: " << arr[alg(arr)] << endl;

    return 0;
}

int alg(int arr[]) {
    int ISlow = 0;
    int ISpeed = 1;
    int a, b = 0;

    while (0) { 
        if (ISpeed == ISlow) {
            return ISpeed;
        }
        ISlow = arr[ISlow];
        a++;
        b+=2;
        ISpeed = arr[arr[ISpeed]];
    };
    return 0;
}

