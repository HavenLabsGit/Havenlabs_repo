/**
  Generated Main Source File

  Company:
    Microchip Technology Inc.

  File Name:
    main.c

  Summary:
    This is the main file generated using PIC10 / PIC12 / PIC16 / PIC18 MCUs

  Description:
    This header file provides implementations for driver APIs for all modules selected in the GUI.
    Generation Information :
        Product Revision  :  PIC10 / PIC12 / PIC16 / PIC18 MCUs - 1.81.7
        Device            :  PIC16F18877
        Driver Version    :  2.00
*/

/*
    (c) 2018 Microchip Technology Inc. and its subsidiaries. 
    
    Subject to your compliance with these terms, you may use Microchip software and any 
    derivatives exclusively with Microchip products. It is your responsibility to comply with third party 
    license terms applicable to your use of third party software (including open source software) that 
    may accompany Microchip software.
    
    THIS SOFTWARE IS SUPPLIED BY MICROCHIP "AS IS". NO WARRANTIES, WHETHER 
    EXPRESS, IMPLIED OR STATUTORY, APPLY TO THIS SOFTWARE, INCLUDING ANY 
    IMPLIED WARRANTIES OF NON-INFRINGEMENT, MERCHANTABILITY, AND FITNESS 
    FOR A PARTICULAR PURPOSE.
    
    IN NO EVENT WILL MICROCHIP BE LIABLE FOR ANY INDIRECT, SPECIAL, PUNITIVE, 
    INCIDENTAL OR CONSEQUENTIAL LOSS, DAMAGE, COST OR EXPENSE OF ANY KIND 
    WHATSOEVER RELATED TO THE SOFTWARE, HOWEVER CAUSED, EVEN IF MICROCHIP 
    HAS BEEN ADVISED OF THE POSSIBILITY OR THE DAMAGES ARE FORESEEABLE. TO 
    THE FULLEST EXTENT ALLOWED BY LAW, MICROCHIP'S TOTAL LIABILITY ON ALL 
    CLAIMS IN ANY WAY RELATED TO THIS SOFTWARE WILL NOT EXCEED THE AMOUNT 
    OF FEES, IF ANY, THAT YOU HAVE PAID DIRECTLY TO MICROCHIP FOR THIS 
    SOFTWARE.
*/

#include "mcc_generated_files/mcc.h"
#include <xc.h>
#include <stdio.h>
#include <pic16f18877.h>
#include "../../PIC16F18877/libs/i2c_drivers.h"
#include "../../PIC16F18877/libs/thermo.h"


   
float faren, high, low;
uint16_t high_alert = 0x1750;
uint16_t low_alert = 0x1640;
void main(void)

{
    SYSTEM_Initialize();
    I2C_Init();
 
  
    Config_temp(0x00, FQ4, 0x00, 0x00, 0x00);
    High_limit(high_alert);
    Low_limit(low_alert);
   // Read_High_limit();
   // Read_Low_limit();
   // Read_Config_temp();
    while(1){
    faren = Read_temp();
 //   high = Read_high();
 //   low = Read_low();
    
    
   
  if(PORTAbits.RA1 == 0){ 
  //if(PORTBbits.RB5 == 0){
        LATA2 = 0;
        //LATC7 = 1;
        LATA7 = 0;
    }
    else{
        LATA2 = 1;
      //LATC7 = 0;
        LATA7 = 1;
    }
    
    }
}

