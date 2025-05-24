/*
 * File:   Main.c
 * Author: ryan
 *
 * Created on June 20, 2021, 4:09 PM
 */


// PIC16F18877 Configuration Bit Settings

// 'C' source line config statements

// CONFIG1
#pragma config FEXTOSC = OFF    // External Oscillator mode selection bits (Oscillator not enabled)
#pragma config RSTOSC = HFINT1   // Power-up default value for COSC bits (LFINTOSC)
#pragma config CLKOUTEN = OFF   // Clock Out Enable bit (CLKOUT function is disabled; i/o or oscillator function on OSC2)
#pragma config CSWEN = ON       // Clock Switch Enable bit (Writing to NOSC and NDIV is allowed)
#pragma config FCMEN = ON       // Fail-Safe Clock Monitor Enable bit (FSCM timer enabled)

// CONFIG2
#pragma config MCLRE = OFF       // Master Clear Enable bit (MCLR pin is Master Clear function)
#pragma config PWRTE = OFF      // Power-up Timer Enable bit (PWRT disabled)
#pragma config LPBOREN = OFF    // Low-Power BOR enable bit (ULPBOR disabled)
#pragma config BOREN = ON       // Brown-out reset enable bits (Brown-out Reset Enabled, SBOREN bit is ignored)
#pragma config BORV = LO        // Brown-out Reset Voltage Selection (Brown-out Reset Voltage (VBOR) set to 1.9V on LF, and 2.45V on F Devices)
#pragma config ZCD = OFF        // Zero-cross detect disable (Zero-cross detect circuit is disabled at POR.)
#pragma config PPS1WAY = ON     // Peripheral Pin Select one-way control (The PPSLOCK bit can be cleared and set only once in software)
#pragma config STVREN = ON      // Stack Overflow/Underflow Reset Enable bit (Stack Overflow or Underflow will cause a reset)

// CONFIG3
#pragma config WDTCPS = WDTCPS_31// WDT Period Select bits (Divider ratio 1:65536; software control of WDTPS)
#pragma config WDTE = OFF       // WDT operating mode (WDT Disabled, SWDTEN is ignored)
#pragma config WDTCWS = WDTCWS_7// WDT Window Select bits (window always open (100%); software control; keyed access not required)
#pragma config WDTCCS = SC      // WDT input clock selector (Software Control)

// CONFIG4
#pragma config WRT = OFF        // UserNVM self-write protection bits (Write protection off)
#pragma config SCANE = available// Scanner Enable bit (Scanner module is available for use)
#pragma config LVP = ON         // Low Voltage Programming Enable bit (Low Voltage programming enabled. MCLR/Vpp pin function is MCLR.)

// CONFIG5
#pragma config CP = OFF         // UserNVM Program memory code protection bit (Program Memory code protection disabled)
#pragma config CPD = OFF        // DataNVM code protection bit (Data EEPROM code protection disabled)

// #pragma config statements should precede project file includes.
// Use project enums instead of #define for ON and OFF.

#include <xc.h>
#include <stdint.h>
#define _XTAL_FREQ 500000 // osciliator frequency 
void main()
{
    uint8_t db_cnt; //debounce counter
    
    //*** Initialization
    
    //configure portfor delay

    LATA = 0;  //starts with all output pins low
    TRISA = 0b11111101;    //configure RA1 (only) as an output
     ANSELA = 0b00000000; //Sets pins to Digital 
    
    
    // configure oscillator
    OSCENbits.MFOEN = 1; // enable 500kHz clock
    OSCFRQbits.HFFRQ = 0b000; // Set clock to 1 MHz

    //*** Main loop
    for (;;)
    {
        //wait for button press
        while (PORTAbits.RA3 == 1);  // wait until RA3 low
            
        
        // toggle LED
        LATAbits.LATA1 = ~LATAbits.LATA1;   // toggle RA1 output
        
        //wait for button release, debounce by counting
        for (db_cnt = 0; db_cnt <= 10; db_cnt++)
        {
            __delay_ms(1);   // sample every 1ms
            if (PORTAbits.RA3 == 0) //if button down (RA3 low)
                db_cnt = 0;        //restart count
        }                          // until button down for 10 successive reads
        }
    }
    



