#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy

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

def lbox_singled(x, a, b, c):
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

def lboxd(x, a, b, c):
    y = []
    for i in range(0, 4):
        y0 = copy.deepcopy(lbox_singled(copy.deepcopy(x[i]), a, b, c))
        y.append(y0)
    return y

def lbox_singleud(x, a, b, c):
    xl = copy.deepcopy(x[0 : 16])
    xu = copy.deepcopy(x[16 : 32])
    xua = lcr(xu, a)
    xlc = lcr(xl, c)
    xla = lcr(xl, a)
    xub = lcr(xu, b)
    yl = [0 for ii in range(0, 16)]
    yu = [0 for ii in range(0, 16)]
    for i in range(0, 16):
        if (xl[i] == 2) or (xla[i] == 2) or (xub[i] == 2):
            yl[i] = 2
        else:
            yl[i] = xl[i] ^ xla[i] ^ xub[i]
        if (xu[i] == 2) or (xua[i] == 2) or (xlc[i] == 2):
            yu[i] = 2
        else:
            yu[i] = xu[i] ^ xua[i] ^ xlc[i]
    return yl + yu

def lboxud(x, a, b, c):
    y = []
    for i in range(0, 4):
        y0 = copy.deepcopy(lbox_singleud(copy.deepcopy(x[i]), a, b, c))
        y.append(y0)
    return y

def sboxl(x):
    y = [[0 for jj in range(0, 32)] for ii in range(0, 4)]
    for i in range(0, 32):
        flag = False
        for j in range(0, 4):
            if x[j][i] != 0:
                flag = True
                break
        if flag:
            for j in range(0, 4):
                y[j][i] = 2
    return y

def xord(x, y):
    z = [[0 for jj in range(0, 32)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 32):
            z[i][j] = (x[i][j] ^ y[i][j])
    return z

def xorud(x, y):
    z = [[0 for jj in range(0, 32)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 32):
            if (x[i][j] == 2) or (y[i][j] == 2):
                z[i][j] = 2
            else:
                z[i][j] = (x[i][j] ^ y[i][j])
    return z
