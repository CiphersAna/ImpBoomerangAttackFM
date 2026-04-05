#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy
import math

def cal_ddt(sbox):
    ddt = [[0 for jj in range(0, 16)] for ii in range(0, 16)]
    for alpha in range(0, 16):
        for x0 in range(0, 16):
            x1 = x0 ^ alpha
            beta = sbox[x0] ^ sbox[x1]
            ddt[alpha][beta] += 1
    cddt = [[] for ii in range(0, 16)]
    for alpha in range(0, 16):
        for beta in range(0, 16):
            if ddt[alpha][beta] != 0 and beta not in cddt[alpha]:
                cddt[alpha].append(beta)
    return cddt

def gen_ddt():
    sbox = [0, 1, 2, 3, 4, 13, 15, 6, 8, 11, 5, 14, 12, 7, 10, 9]
    cddt = cal_ddt(sbox)
    return cddt

def gen_ddt_inv():
    sbox = [0, 1, 2, 3, 4, 13, 15, 6, 8, 11, 5, 14, 12, 7, 10, 9]
    sbox_inv = [0 for ii in range(0, 16)]
    for i in range(0, 16):
        sbox_inv[sbox[i]] = i
    cddt = cal_ddt(sbox_inv)
    return cddt

def lcr(x, l):
    y = [0 for i in range(0, 16)]
    for i in range(0, len(x)):
        y[(i + l) % 16] = x[i]
    return y

def rcr(x, l):
    y = [0 for i in range(0, 16)]
    for i in range(0, len(x)):
        y[(i - l) % 16] = x[i]
    return y

def cal_lbox(x, a, b, c):
    xl = copy.deepcopy(x[0 : 16])
    xu = copy.deepcopy(x[16 : 32])
    xua = lcr(xu, a)
    xlc = lcr(xl, c)
    xla = lcr(xl, a)
    xub = lcr(xu, b)
    yl = [0 for ii in range(0, 16)]
    yu = [0 for ii in range(0, 16)]
    for i in range(0, 16):
        yl[i] = xl[i] ^ xla[i] ^ xub[i]
        yu[i] = xu[i] ^ xua[i] ^ xlc[i]
    return yl + yu

def get_num(beta, cddt):
    I = [0, 2, 3, 4, 5, 8, 9, 10, 11, 15, 16, 17, 18, 21, 22, 23, 24, 26, 27, 28, 29, 30]
    n = 1
    for i in I:
        n = n * len(cddt[beta[i]])
    return n

def cal_differential_size():
    cddt = gen_ddt_inv()
    x0 = 12
    x9 = 3
    x10 = 8
    x15 = 1
    x16 = 2
    x17 = 4
    x23 = 4
    x26 = 3
    x27 = 8
    x = [x0, x9, x10, x15, x16, x17, x23, x26, x27]
    n = 0
    print("begin")
    for a0 in cddt[x0]:
        for a9 in cddt[x9]:
            for a10 in cddt[x10]:
                for a15 in cddt[x15]:
                    for a16 in cddt[x16]:
                        for a17 in cddt[x17]:
                            for a23 in cddt[x23]:
                                for a26 in cddt[x26]:
                                    for a27 in cddt[x27]:
                                        alpha = [0 for ii in range(0, 32)]
                                        alpha[0] = a0
                                        alpha[9] = a9
                                        alpha[10] = a10
                                        alpha[15] = a15 ^ 1
                                        alpha[16] = a16
                                        alpha[17] = a17
                                        alpha[23] = a23 ^ 4
                                        alpha[26] = a26
                                        alpha[27] = a27 ^ 4
                                        alpha[4] = 8
                                        alpha[12] = 1
                                        alpha[13] = 2
                                        beta = cal_lbox(alpha, 11, 8, 14)
                                        n = n + get_num(beta, cddt)
    print(n, math.log(n, 2))
    print("end")

if __name__ == "__main__":
    cal_differential_size()
