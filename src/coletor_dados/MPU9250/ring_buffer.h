#ifndef RING_BUFFER_H
#define RING_BUFFER_H

#include <stdint.h>

typedef struct ring_buffer {
    void *buffer;
    uint16_t capacity;
    uint8_t element_size;
    uint16_t head;
    uint16_t tail;
} ring_buffer;

void init_ring_buffer(ring_buffer *buffer, void *memory, uint16_t capacity, uint8_t element_size);
int push_back_ring_buffer(ring_buffer *buffer, void *element);
int pop_front_ring_buffer(ring_buffer *buffer, void *out_element);

#endif // header guard
