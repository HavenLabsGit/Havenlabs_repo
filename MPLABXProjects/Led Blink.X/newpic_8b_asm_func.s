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
    
; CONFIG1
  CONFIG  FEXTOSC = OFF         ; External Oscillator mode selection bits (Oscillator not enabled)
  CONFIG  RSTOSC = LFINT        ; Power-up default value for COSC bits (LFINTOSC)
  CONFIG  CLKOUTEN = OFF        ; Clock Out Enable bit (CLKOUT function is disabled; i/o or oscillator function on OSC2)
  CONFIG  CSWEN = OFF           ; Clock Switch Enable bit (The NOSC and NDIV bits cannot be changed by user software)
  CONFIG  FCMEN = OFF           ; Fail-Safe Clock Monitor Enable bit (FSCM timer disabled)

; CONFIG2
  CONFIG  MCLRE = ON            ; Master Clear Enable bit (MCLR pin is Master Clear function)
  CONFIG  PWRTE = OFF           ; Power-up Timer Enable bit (PWRT disabled)
  CONFIG  LPBOREN = OFF         ; Low-Power BOR enable bit (ULPBOR disabled)
  CONFIG  BOREN = ON            ; Brown-out reset enable bits (Brown-out Reset Enabled, SBOREN bit is ignored)
  CONFIG  BORV = LO             ; Brown-out Reset Voltage Selection (Brown-out Reset Voltage (VBOR) set to 1.9V on LF, and 2.45V on F Devices)
  CONFIG  ZCD = OFF             ; Zero-cross detect disable (Zero-cross detect circuit is disabled at POR.)
  CONFIG  PPS1WAY = ON          ; Peripheral Pin Select one-way control (The PPSLOCK bit can be cleared and set only once in software)
  CONFIG  STVREN = ON           ; Stack Overflow/Underflow Reset Enable bit (Stack Overflow or Underflow will cause a reset)

; CONFIG3
  CONFIG  WDTCPS = WDTCPS_31    ; WDT Period Select bits (Divider ratio 1:65536; software control of WDTPS)
  CONFIG  WDTE = OFF            ; WDT operating mode (WDT Disabled, SWDTEN is ignored)
  CONFIG  WDTCWS = WDTCWS_7     ; WDT Window Select bits (window always open (100%); software control; keyed access not required)
  CONFIG  WDTCCS = SC           ; WDT input clock selector (Software Control)

; CONFIG4
  CONFIG  WRT = OFF             ; UserNVM self-write protection bits (Write protection off)
  CONFIG  SCANE = available     ; Scanner Enable bit (Scanner module is available for use)
  CONFIG  LVP = OFF             ; Low Voltage Programming Enable bit (High Voltage on MCLR/Vpp must be used for programming)

; CONFIG5
  CONFIG  CP = OFF              ; UserNVM Program memory code protection bit (Program Memory code protection disabled)
  CONFIG  CPD = OFF             ; DataNVM code protection bit (Data EEPROM code protection disabled)
    
;*****************

PSECT resetVec,class=CODE,delta=2	; processor reset vector
  resetVec:
    PAGESEL start
    goto start
    
PSECT code  
start:
	
	movlw 0b11111101
	banksel TRISA
	movwf TRISA
	
	movlw 0b00000010
	banksel LATA
	movwf LATA
	
	goto $
	
END 