#include "tacometro.h"
#include <pigpio.h>
#include <sys/time.h>
#include <stdlib.h>

#if ENABLE_TACOMETRO

volatile float current_rpm = 0.0f;

static uint64_t get_time_us() {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (uint64_t)tv.tv_sec * 1000000ULL + tv.tv_usec;
}

void tacho_isr(int gpio, int level, uint32_t tick) {
    static uint64_t last = 0;
    if (level == 1) {
        uint64_t now = get_time_us();
        if (last > 0) {
            uint64_t delta = now - last;
            if (delta > 0) {
                current_rpm = 60e6f / delta;
            }
        }
        last = now;
    }
}

void setup_tacometro() {
    if (gpioInitialise() < 0) {
        fprintf(stderr, "Erro ao iniciar pigpio\n");
        exit(1);
    }

    gpioSetMode(TACHO_GPIO_PIN, PI_INPUT);
    gpioSetPullUpDown(TACHO_GPIO_PIN, PI_PUD_UP);
    gpioSetAlertFunc(TACHO_GPIO_PIN, tacho_isr);
}

#endif
