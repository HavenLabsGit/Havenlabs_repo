#include <iostream>
#include <vector>
using namespace std;

int main(){

    vector <int> vec( 3, 100 );

    cout << "Vector size: " << vec.size() << endl;
    cout << "Is empty?: " << vec.empty() << endl;
    cout << "First element: " << vec.at(0) << endl;

    vec.pop_back(); // Remove final element
    cout << "Vector size: " << vec.size() << endl;
    cout << "Final Element: " << vec.back() << endl;

    vec.clear(); // Removes all elements
    cout << "Vector size: " << vec.size() << endl;

    vec.push_back(200); // Add an element
    cout << "Vector size: " << vec.size() << endl;
    cout << "First element " << vec.front() << endl;

    return 0;
}
