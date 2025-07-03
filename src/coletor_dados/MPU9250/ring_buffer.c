#include "ring_buffer.h"

#include <stdint.h>
#include <stdio.h>
#include <string.h>

void init_ring_buffer(ring_buffer *buffer, void *memory, uint16_t capacity, uint8_t element_size) {
    buffer->buffer = memory;
    buffer->capacity = capacity;
    buffer->element_size = element_size;
    buffer->head = 0;
    buffer->tail = 0;
}

int push_back_ring_buffer(ring_buffer *buffer, void *element) {
    uint16_t new_head = buffer->head + 1;
    if(new_head >= buffer->capacity) {
        new_head = 0;
    }

    if(new_head != buffer->tail) {
        memcpy(buffer->buffer + (buffer->head * buffer->element_size), element, buffer->element_size);
        buffer->head = new_head;
        return 1;
    }
    
    printf("buffer is full\n");
    return 0;
}

int pop_front_ring_buffer(ring_buffer *buffer, void *out_element) {
    if (buffer->head == buffer->tail) {
        return 0;
    }

    memcpy(out_element, buffer->buffer + (buffer->tail * buffer->element_size), buffer->element_size);

    buffer->tail++;
    if(buffer->tail >= buffer->capacity) {
        buffer->tail = 0;
    }
    return 1;
}
