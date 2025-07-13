
/* Challenge - create a C program that defines an enum
 * and uses that type to display the values of some variables.
 *
 * For this challenge, create an enum type of Company. Only valid types are:
 * GOOGLE, FACEBOOK, XEROX, YAHOO, EBAY, MICROSOFT
 *
 * The program should display as output, the value of the three variables with each
 * variable seperated by a newline.  */


#include <stdio.h>

int main(){

    // Enum of companies
    enum company {GOOGLE, FACEBOOK, XEROX, YAHOO, EBAY, MICROSOFT};

    enum company google = GOOGLE;
    enum company xerox = XEROX;
    enum company ebay = EBAY;

    printf("Company Google is: %d \n", google);
    printf("Company Xerox is: %d \n", xerox);
    printf("Company ebay is: %d \n", ebay);
}
