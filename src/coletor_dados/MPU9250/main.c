#include "mpu9250.h"
#include "tacometro.h"
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/time.h>
#include <stdint.h>

#define SAMPLE_PERIOD_US 1000

void add_us_to_timeval(struct timeval *tv, uint64_t us) {
    tv->tv_usec += us;
    if (tv->tv_usec >= 1000000) {
        tv->tv_sec += tv->tv_usec / 1000000;
        tv->tv_usec %= 1000000;
    }
}

uint64_t timeval_to_us(struct timeval *tv) {
    return (uint64_t)tv->tv_sec * 1000000ULL + tv->tv_usec;
}

void wait_until(struct timeval *target) {
    struct timeval now;
    gettimeofday(&now, NULL);
    int64_t diff = timeval_to_us(target) - timeval_to_us(&now);
    if (diff > 0) {
        usleep(diff);
    }
}

int main() {
    int fd = spi_init("/dev/spidev0.0");
    if (fd < 0) {
        printf("Erro ao inicializar a SPI");
        return 1;
    }

    mpu9250_init(fd);

    float ax, ay, az;
    struct timeval tv, target;
    gettimeofday(&target, NULL);

    #if ENABLE_TACOMETRO
        setup_tacometro();
        printf("X, Y, Z, RPM, sec, usec\n");
    #else
        printf("X, Y, Z, sec, usec\n");
    #endif

    float current_rpm = 0;
    for (int i = 0; i < 10000; i++) {
        gettimeofday(&tv, NULL);

        read_accel(fd, &ax, &ay, &az);
        #if ENABLE_TACOMETRO
            current_rpm = get_rpm();
            printf("%.6f, %.6f, %.6f, %.2f, %ld, %.6ld\n", ax, ay, az, current_rpm, tv.tv_sec, tv.tv_usec);
        #else
            printf("%.6f, %.6f, %.6f, %ld, %.6ld\n", ax, ay, az, tv.tv_sec, tv.tv_usec);
        #endif

        add_us_to_timeval(&target, SAMPLE_PERIOD_US);

        wait_until(&target);
    }

    shutdown_tacometro();
    spi_close(fd);
    return 0;
}