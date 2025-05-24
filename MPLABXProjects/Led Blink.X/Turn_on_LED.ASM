;*******************************************************************************
;
;    Filename:		Turn_on_LED.ASM
;    Date:		12/25/2020
;    File Version:	0.1
;    
;    Author:		Ryan Kalysten
;    Company:		SunShineGarden
;   
;*******************************************************************************
;   Architecture:	Baseline PIC
;    Processor:		16F18877
;    
;*******************************************************************************
;    Description: Turns LED on and remains on untill power is removed
;
;*******************************************************************************
;
;   Pin Assignments: 
;       ANA0 = Indicator LED
;	ANA1 = Indicator LED
;
;*******************************************************************************
    PROCESSOR 16F18877
    #include <xc.inc>
    
    ;configuration word 1
    CONFIG FCMEN=OFF
    CONFIG CSWEN=OFF
    CONFIG CLKOUTEN=OFF
    CONFIG RSTOSC=LFINT
    CONFIG FEXTOSC=OFF
    
    ;configuration word 2
    CONFIG STVREN=ON
    CONFIG BORV=LOW
    CONFIG BOREN=ON
    CONFIG MCLRE=ON
    
    ;configuration word 3
    CONFIG WRT
    
    ;*****variable definitions
    TEMP_VAR	UDATA
    temp	RES	1
;*****************

	PSECT resetVec, class=CODE, delta=2
	resetVec:
	    PAGESEL main
	    goto main
	    
PSECT code
 main:
	BANKSEL PORTA
	CLRF PORTA  ;Init PORTA
	BANKSEL LATA
	CLRF LATA
	BANKSEL TRISA
	MOVLW B'01111111'
	MOVWF TRISA
ledon:
	BANKSEL LATA
	BSF LATA0
	
	GOTO $
	
END resetVec
	
	
    
    
    
    
    
    