/*
 * File:   newmain.c
 * Author: ryan
 *
 * Created on April 13, 2022, 10:50 AM
 */


#include <xc.h>

#include "../../Nextcloud/Programming/PIC/Projects/PIC16F18877/libs/test.h"
#include "../../Nextcloud/Programming/PIC/Projects/PIC16F18877/libs/thermo.h"



   
uint8_t data1, data2;     

void main(void)
{
    SSP1_I2C_Init();
    Read_temp(&data1, &data2);
    printf( "Values are %i and %i\n\r", data1, data2);
        
}