#ifndef TACOMETRO_H
#define TACOMETRO_H

#include <stdio.h>
#include <stdint.h>

#define ENABLE_TACOMETRO 1
#define TACHO_GPIO_PIN 25

// extern volatile float current_rpm;
void setup_tacometro();
void shutdown_tacometro();
float get_rpm();

#endif