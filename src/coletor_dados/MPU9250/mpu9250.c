#include "mpu9250.h"
#include <stdio.h>
#include <stdint.h>
#include <fcntl.h>
#include <linux/spi/spidev.h>
#include <sys/ioctl.h>
#include <unistd.h>
#include <math.h>
#include <string.h>

#define ACCEL_FS_SEL 0 // 0: ±2g, 1: ±4g, 2: ±8g, 3: ±16g
#define WHO_AM_I 0x75

#define REG_PWR_MGMT_1   0x6B
#define REG_SMPLRT_DIV   0x19
#define REG_CONFIG       0x1A
#define REG_ACCEL_CONFIG 0x1C
#define REG_ACCEL_CONFIG2 0x1D
#define REG_USER_CTRL    0x6A
#define REG_ACCEL_XOUT_H 0x3B
#define REG_ACCEL_YOUT_H 0x3D
#define REG_ACCEL_ZOUT_H 0x3F

static uint8_t spi_mode = SPI_MODE_0;
static uint8_t bits_per_word = 8;
static uint32_t spi_speed = 1000000;

#if ACCEL_FS_SEL == 0
    static float sensitivity = 16384.0f;
#elif ACCEL_FS_SEL == 1
    static float sensitivity = 8192.0f;
#elif ACCEL_FS_SEL == 2
    static float sensitivity = 4096.0f;
#elif ACCEL_FS_SEL == 3
    static float sensitivity = 2048.0f;
#else
    static float sensitivity = 1.0f;
    #error "Defina uma sensibilidade valida!"
#endif

int spi_init(const char *device) {
    int fd = open(device, O_RDWR);
    if (fd < 0) {
        perror("Erro ao abrir SPI");
        return -1;
    }

    ioctl(fd, SPI_IOC_WR_MODE, &spi_mode);
    ioctl(fd, SPI_IOC_WR_MAX_SPEED_HZ, &spi_speed);

    return fd;
}

void spi_close(int fd) {
    close(fd);
}

void spi_write_reg(int fd, uint8_t reg, uint8_t value) {
    uint8_t tx[2] = { reg & 0x7F, value };
    struct spi_ioc_transfer tr = {
        .tx_buf = (unsigned long)tx,
        .rx_buf = 0,
        .len = 2,
        .speed_hz = spi_speed,
        .bits_per_word = bits_per_word,
    };

    if (ioctl(fd, SPI_IOC_MESSAGE(1), &tr) < 1) {
        perror("Falha na transferência SPI");
    }
}

uint8_t spi_read_regs(int fd, uint8_t reg, uint8_t *buffer, size_t len) {
    uint8_t tx[len + 1];
    uint8_t rx[len + 1];

    memset(tx, 0, sizeof(tx));
    tx[0] = reg | 0x80; // MSB = 1 → operação de leitura

    struct spi_ioc_transfer tr = {
        .tx_buf = (unsigned long)tx,
        .rx_buf = (unsigned long)rx,
        .len = len + 1,
        .speed_hz = spi_speed,
        .bits_per_word = bits_per_word,
    };

    if (ioctl(fd, SPI_IOC_MESSAGE(1), &tr) < 1) {
        fprintf(stderr, "Falha na leitura SPI");
        return -1;
    }

    memcpy(buffer, &rx[1], len);
    return 0;
}

uint8_t spi_read_reg(int fd, uint8_t reg) {
    uint8_t value;
    if (spi_read_regs(fd, reg, &value, 1) != 0) {
        fprintf(stderr, "Falha ao ler registrador 0x%02X\n", reg);
        return 0xFF;
    }
    return value;
}

int16_t read_word(int fd, uint8_t reg) {
    uint8_t high = spi_read_reg(fd, reg);
    uint8_t low = spi_read_reg(fd, reg + 1);
    int16_t value = (high << 8) | low;
    return value;
}

void mpu9250_init(int fd) {
    spi_write_reg(fd, REG_USER_CTRL, 0x10); // Desabilita I2C e ativa SPI
    spi_write_reg(fd, REG_PWR_MGMT_1, 0x00); // Sai do modo de sleep
    usleep(100000);
    spi_write_reg(fd, REG_ACCEL_CONFIG2, 0x01); // Filtro passa-baixa: 218Hz (1 kHz base rate)
    spi_write_reg(fd, REG_ACCEL_CONFIG, ACCEL_FS_SEL << 3);
    spi_write_reg(fd, REG_SMPLRT_DIV, 0x00); // Sample rate = Gyro output rate / (1 + SMPLRT_DIV)

    uint8_t who_am_i = spi_read_reg(fd, WHO_AM_I);
    if (who_am_i != 0x71) {
        fprintf(stderr, "Erro: MPU9250 WHO_AM_I retornou 0x%02X\n", who_am_i);
    }
}

void read_accel(int fd, float *ax, float *ay, float *az) {
    uint8_t data[6];
    if (spi_read_regs(fd, REG_ACCEL_XOUT_H, data, 6) != 0) {
        fprintf(stderr, "Erro ao ler acelerômetro\n");
        return;
    }

    int16_t raw_x = (data[0] << 8) | data[1];
    int16_t raw_y = (data[2] << 8) | data[3];
    int16_t raw_z = (data[4] << 8) | data[5];

    *ax = raw_x / sensitivity;
    *ay = raw_y / sensitivity;
    *az = raw_z / sensitivity;
}
