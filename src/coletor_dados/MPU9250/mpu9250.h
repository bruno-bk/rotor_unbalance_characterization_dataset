#ifndef MPU9250_H
#define MPU9250_H

int spi_init(const char *device);
void spi_close(int fd);
void mpu9250_init(int fd);
void read_accel(int fd, float *ax, float *ay, float *az);

#endif
