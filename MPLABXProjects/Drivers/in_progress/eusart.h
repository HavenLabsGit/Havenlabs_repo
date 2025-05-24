#ifndef EUSART_H_
#define EUSART_H_

#include "../libs/pic16f18877.h"

/***************************************************************************
 =============================== TX1STA ===================================
 ================ TRANSMIT STATUS AND CONTROL REGISTER ====================
 ***************************************************************************/

// CSRC doesn't matter for async
#define SYNC_MODE                                                              \
  do {                                                                         \
    SYNC = 0;                                                                  \
  } while (0)

#define SYNC_MASTER                                                            \
  do {                                                                         \
    CSRC = 1;                                                                  \
  } while (0)

#define SYNC_SLAVE                                                             \
  do {                                                                         \
    CSRC = 0;                                                                  \
  } while (0)

#define TX_8BIT                                                                \
  do {                                                                         \
    TX9 = 0;                                                                   \
  } while (0)
#define TX_9BIT                                                                \
  do {                                                                         \
    TX9 = 1;                                                                   \
  } while (0)

// Transmit enable is bit TXEN

#define ASYNC_MODE                                                             \
  do {                                                                         \
    SYNC = 0;                                                                  \
  } while (0)

#define SEND_BREAK                                                             \
  do {                                                                         \
    SENDB = 1;                                                                 \
  } while (0)

#define BAUD_HIGH_SPEED                                                        \
  do {                                                                         \
    BRGH = 1                                                                   \
  } while (0)

#define BAUD_LOW_SPEED                                                         \
  do {                                                                         \
    BRGH = 0                                                                   \
  } while (0)
#define TX_REG_STATUS TRMT

/***************************************************************************
 =============================== RC1STA ===================================
 ================ RECEIVE STATUS AND CONTROL REGISTER =====================
 ***************************************************************************/

// SPEN Serial port enable bit

#define RX_8BIT                                                                \
  do {                                                                         \
    RX9 = 0;                                                                   \
  } while (0)
#define RX_9BIT                                                                \
  do {                                                                         \
    RX9 = 1;                                                                   \
  } while (0)

// Ignore for ASYNC
#define SINGLE_RX_EN                                                           \
  do {                                                                         \
    SREN = 1;                                                                  \
  } while (0)
#define SINGLE_RX_DIS                                                          \
  do {                                                                         \
    SREN = 0;                                                                  \
  } while (0)

#endif // EUSART_H_
