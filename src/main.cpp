#include <iostream>

using namespace::std; // Using makes it so you dont have to do std:: in front of things like cin and cout

int getUserNumber(); // Input Validator
void displayMenu(); //game picker
void calculatorSample();
void favoriteColor();

int main() {

	int choice;
	do {
		cout << "Select a function. Press 0 to exit.\n";
		cout << "1. Calculator\n";
		cout << "2. Pick a game\n";
		cout << "3. Tell me your favortie color.\n";
		cout << "0. Exit, \n";
		choice = getUserNumber();

		switch (choice) {
			case 0: // This just exits, only is here to not go through the default case.
				break;
			case 1:
				calculatorSample();
				break;
			case 2:
				displayMenu();
				break;
			case 3:
				favoriteColor();
				break;
			default:
				cout << "Invalid Option, Please Choose Again!\n";
				break;
		}
	} while (choice != 0);
	
	cout << "Ending.\n";
}

int getUserNumber(){
	int input = -1;

	do
	{
		cin >> input;

		if (cin.fail())
		{
			cin.clear();
			cin.ignore(10000, '\n');
			cout << "Invalid input. Try again.\n";
			input = -1;
		}
	}
	while(input < 0);

	return input;
}

void displayMenu() {
	int whichMenu = getUserNumber();
} // At this closing bracket, the variable whichMenu will cease to exist

void calculatorSample() {

}

void favoriteColor(){

}
