#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy

def lcr(x, l):
    y = [0 for i in range(0, 32)]
    for i in range(0, len(x)):
        y[(i + l) % 32] = x[i]
    return y

def rcr(x, l):
    y = [0 for i in range(0, 32)]
    for i in range(0, len(x)):
        y[(i - l) % 32] = x[i]
    return y

def m0(x0, y0):
    s1x = lcr(x0, 1)
    s3y = lcr(y0, 3)
    x1 = [0 for ii in range(0, len(x0))]
    y1 = [0 for ii in range(0, len(y0))]
    for i in range(0, len(x0)):
        x1[i] = (s1x[i] ^ y0[i])
        y1[i] = (s1x[i] ^ y0[i] ^ s3y[i])
    return x1, y1

def m0_inv(x0, y0):
    xx1 = [0 for ii in range(0, len(x0))]
    yy1 = [0 for ii in range(0, len(y0))]
    for i in range(0, len(x0)):
        yy1[i] = x0[i] ^ y0[i]
    y1 = copy.deepcopy(rcr(copy.deepcopy(yy1), 3))
    for i in range(0, len(x0)):
        xx1[i] = x0[i] ^ y1[i]
    x1 = copy.deepcopy(rcr(copy.deepcopy(xx1), 1))
    return x1, y1

def m1(x0, y0):
    s9x = lcr(x0, 9)
    s28y = lcr(y0, 28)
    x1 = [0 for ii in range(0, len(x0))]
    y1 = [0 for ii in range(0, len(y0))]
    for i in range(0, len(x0)):
        x1[i] = (s9x[i] ^ y0[i])
        y1[i] = (s9x[i] ^ y0[i] ^ s28y[i])
    return x1, y1

def m1_inv(x0, y0):
    xx1 = [0 for ii in range(0, len(x0))]
    yy1 = [0 for ii in range(0, len(y0))]
    for i in range(0, len(x0)):
        yy1[i] = x0[i] ^ y0[i]
    y1 = copy.deepcopy(rcr(copy.deepcopy(yy1), 28))
    for i in range(0, len(x0)):
        xx1[i] = x0[i] ^ y1[i]
    x1 = copy.deepcopy(rcr(copy.deepcopy(xx1), 9))
    return x1, y1

def header1r(x):
    y0, y1 = m0_inv(x[0], x[1])
    y2, y3 = m1_inv(x[2], x[3])
    y4, y5 = m0_inv(x[4], x[5])
    y6, y7 = m1_inv(x[6], x[7])
    return [y0, y1, y2, y3, y4, y5, y6, y7]

def headerks(bk, rns):
    hrk = []
    x0 = copy.deepcopy(bk)
    for r in rns:
        hrk.append(copy.deepcopy(x0))
        if r % 2 == 1:
            y = copy.deepcopy([x0[0], x0[2], x0[1], x0[3], x0[4], x0[6], x0[5], x0[7]])
            x0 = copy.deepcopy(header1r(y))
        else:
            y = copy.deepcopy([x0[0], x0[4], x0[2], x0[6], x0[1], x0[5], x0[3], x0[7]])
            x0 = copy.deepcopy(header1r(y))
    hrk.append(copy.deepcopy(x0))
    return hrk

def trailer1r(x):
    y0, y1 = m0(x[0], x[1])
    y2, y3 = m1(x[2], x[3])
    y4, y5 = m0(x[4], x[5])
    y6, y7 = m1(x[6], x[7])
    return [y0, y1, y2, y3, y4, y5, y6, y7]

def trailerks(ek, rns):
    trk = []
    x0 = copy.deepcopy(ek)
    for r in rns:
        trk.append(copy.deepcopy(x0))
        if r % 2 == 0:
            x0 = copy.deepcopy(trailer1r(x0))
            x0 = copy.deepcopy([x0[0], x0[2], x0[1], x0[3], x0[4], x0[6], x0[5], x0[7]])
        else:
            x0 = copy.deepcopy(trailer1r(x0))
            x0 = copy.deepcopy([x0[0], x0[4], x0[2], x0[6], x0[1], x0[5], x0[3], x0[7]])
    trk.append(copy.deepcopy(x0))
    return trk
