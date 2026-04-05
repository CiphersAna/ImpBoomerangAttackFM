#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy

def check_zero(x):
    flag = True
    for i in range(0, 4):
        y = x[i] ^ x[i + 4] ^ x[i + 8] ^ x[i + 12]
        if y != 0:
            flag = False
            break
    return flag

def get_value(x):
    z = 0
    for i in range(0, 4):
        y = x[i] ^ x[i + 4] ^ x[i + 8] ^ x[i + 12]
        z = z ^ (y << i)
    return z

def lfsr_forward(x):
    x0 = [x[0], x[1], x[2], x[3]]
    x1 = [x[4], x[5], x[6], x[7]]
    x2 = [x[8], x[9], x[10], x[11]]
    x3 = [x[12], x[13], x[14], x[15]]

    xx0 = x0
    xx1 = [x1[3] ^ x1[2], x1[0], x1[1], x1[2]]
    xx2 = [x2[1], x2[2], x2[3], x2[0] ^ x2[3]]
    xx3 = [x3[1] ^ x3[2], x3[2] ^ x3[3], x3[0], x3[1]]

    y = xx0 + xx1 + xx2 + xx3

    return y

def v_forward():
    s = []
    for v in range(0, 65536):
        x0 = [((v >> i) & 0x1) for i in range(0, 16)]
        x1 = lfsr_forward(x0)
        x2 = lfsr_forward(x1)
        x3 = lfsr_forward(x2)
        if check_zero(x1) and check_zero(x2) and check_zero(x3):
            if get_value(x0) == 7:
                print(x0)
    return s

def lfsr_backward(x):
    x0 = [x[0], x[1], x[2], x[3]]
    x1 = [x[4], x[5], x[6], x[7]]
    x2 = [x[8], x[9], x[10], x[11]]
    x3 = [x[12], x[13], x[14], x[15]]

    xx0 = x0
    xx1 = [x1[1], x1[2], x1[3], x1[0] ^ x1[3]]
    xx2 = [x2[2] ^ x2[3], x2[0], x2[1], x2[2]]
    xx3 = [x3[2], x3[3], x3[0] ^ x3[3], x3[0] ^ x3[1] ^ x3[3]]

    y = xx0 + xx1 + xx2 + xx3

    return y

def v_backward():
    s = []
    for v in range(0, 65536):
        x0 = [((v >> i) & 0x1) for i in range(0, 16)]
        x1 = lfsr_backward(x0)
        x2 = lfsr_backward(x1)
        x3 = lfsr_backward(x2)
        if check_zero(x1) and check_zero(x2) and check_zero(x3):
            if get_value(x0) == 8:
                print(x0)
    return s

v_forward()
v_backward()

