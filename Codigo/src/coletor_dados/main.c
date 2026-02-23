#include "mpu9250.h"
#include "tacometro.h"
#include "ring_buffer.h"
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/time.h>
#include <stdint.h>
#include <pthread.h>
#include <sched.h>

#define SAMPLE_PERIOD_US 1000

#define ELEMENTS_IN_BUFFER 1000

volatile int stop_thread_acquisition = 0;

typedef struct all_data {
    float ax;
    float ay;
    float az;
    float rpm;
    struct timeval tv;
} all_data;
pthread_mutex_t rb_mutex = PTHREAD_MUTEX_INITIALIZER;
ring_buffer buffer;

void add_us_to_timespec(struct timespec *ts, long us) {
    ts->tv_nsec += (us % 1000000) * 1000;
    ts->tv_sec += us / 1000000 + ts->tv_nsec / 1000000000;
    ts->tv_nsec %= 1000000000;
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

void set_realtime_priority() {
    struct sched_param param;
    param.sched_priority = 99;

    if (pthread_setschedparam(pthread_self(), SCHED_FIFO, &param) != 0) {
        perror("Erro ao configurar prioridade da thread");
    }
}

void* thread_acquisition(void* arg) {
    int fd = *(int*)arg;
    uint32_t i = 0;
    struct timespec target;
    clock_gettime(CLOCK_MONOTONIC, &target);

    set_realtime_priority();

    while (stop_thread_acquisition == 0) {
        all_data sample;
        read_accel(fd, &sample.ax, &sample.ay, &sample.az);
        #if ENABLE_TACOMETRO
            sample.rpm = get_rpm();
        #endif
        gettimeofday(&sample.tv, NULL);

        pthread_mutex_lock(&rb_mutex);
        push_back_ring_buffer(&buffer, &sample);
        pthread_mutex_unlock(&rb_mutex);

        add_us_to_timespec(&target, SAMPLE_PERIOD_US);
        clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, &target, NULL);

        if(i++ > UINT32_MAX) break;
    }

    return NULL;
}

int init_hw() {
    int fd = spi_init("/dev/spidev0.0");
    if (fd < 0) {
        printf("Erro ao inicializar a SPI");
        return 1;
    }

    mpu9250_init(fd);

    return fd;
}

void finish_hw(int fd) {
    shutdown_tacometro();
    spi_close(fd);
}

uint64_t get_time_us(struct timeval tv) {
    return (uint64_t)tv.tv_sec * 1000000ULL + tv.tv_usec;
}

int main() {
    int fd = init_hw();
    static all_data ptr[ELEMENTS_IN_BUFFER];
    init_ring_buffer(&buffer, ptr, ELEMENTS_IN_BUFFER, sizeof(struct all_data));

    pthread_t acq_thread;
    pthread_create(&acq_thread, NULL, thread_acquisition, &fd);

    #if ENABLE_TACOMETRO
        setup_tacometro();
        printf("X, Y, Z, RPM, sec, usec\n");
    #else
        printf("X, Y, Z, sec, usec\n");
    #endif

    all_data output;
    uint64_t counter = 0;

    while (1) {
        pthread_mutex_lock(&rb_mutex);
        int has_data = pop_front_ring_buffer(&buffer, &output);
        pthread_mutex_unlock(&rb_mutex);

        if (has_data) {
            printf("%.6f, %.6f, %.6f, %.2f, %ld, %ld\n",
                output.ax, output.ay, output.az, output.rpm, output.tv.tv_sec, output.tv.tv_usec);
            if(++counter >= 30000) break;
        } else {
            usleep(5000);
        }
    }

    stop_thread_acquisition = 1;
    pthread_join(acq_thread, NULL);

    finish_hw(fd);
    return 0;
}
