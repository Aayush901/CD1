#include <iostream>   // Header file for input and output
using namespace std;  // Allows us to use standard names without std::

/*
   This is a multi-line comment
   Program: Addition of two numbers
   Author: Student
*/

int main() {

    // Declare variables
    int a, b, sum;

    // Taking input from user
    cout << "Enter first number: ";
    cin >> a;

    cout << "Enter second number: ";
    cin >> b;

    // Calculate sum
    sum = a + b;

    // Display result
    cout << "Sum is: " << sum << endl;

    return 0;  // End of program
}