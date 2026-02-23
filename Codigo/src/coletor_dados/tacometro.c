#include "tacometro.h"
#include <gpiod.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <unistd.h>
#include <sys/time.h>
#include <pthread.h>

#if ENABLE_TACOMETRO

#define CHIP_NAME "/dev/gpiochip0"

static volatile int tacho_running = 1;
static volatile float current_rpm = 0.0f;

static pthread_t tacho_thread;

static uint64_t get_time_us() {
    struct timeval tv;
    gettimeofday(&tv, NULL);
    return (uint64_t)tv.tv_sec * 1000000ULL + tv.tv_usec;
}

void *taco_loop(void *arg) {
    struct gpiod_chip *chip = gpiod_chip_open(CHIP_NAME);
    if (!chip) {
        perror("Erro ao abrir gpiochip");
        return NULL;
    }

    struct gpiod_line *line = gpiod_chip_get_line(chip, TACHO_GPIO_PIN);
    if (!line) {
        perror("Erro ao obter linha GPIO");
        gpiod_chip_close(chip);
        return NULL;
    }

    if (gpiod_line_request_both_edges_events(line, "tacometro") < 0) {
        perror("Erro ao configurar evento de borda");
        gpiod_chip_close(chip);
        return NULL;
    }

    struct gpiod_line_event event;
    struct timespec ts = { 1, 0 };
    uint64_t last = 0;

    while (tacho_running) {
        int ret = gpiod_line_event_wait(line, &ts);
        if (ret < 0) {
            printf("Erro ao esperar evento");
            break;
        }
        if (ret == 0) {
            current_rpm = 0;
            continue;
        }

        if (gpiod_line_event_read(line, &event) < 0) {
            perror("Erro ao ler evento");
            break;
        }

        if (event.event_type == GPIOD_LINE_EVENT_RISING_EDGE) {
            uint64_t now = get_time_us();
            if (last > 0) {
                uint64_t delta = now - last;
                if (delta > 500) {
                    current_rpm = 60e6f / delta;
                    last = now;
                }
            } else {
                last = now;
            }
        }
    }

    gpiod_line_release(line);
    gpiod_chip_close(chip);
    return NULL;
}

float get_rpm() {
    return current_rpm;
}

void setup_tacometro() {
    if (pthread_create(&tacho_thread, NULL, taco_loop, NULL) != 0) {
        fprintf(stderr, "Erro ao iniciar thread do tacômetro\n");
        exit(1);
    }
}

void shutdown_tacometro() {
    tacho_running = 0;
    pthread_join(tacho_thread, NULL);
}

#endif
