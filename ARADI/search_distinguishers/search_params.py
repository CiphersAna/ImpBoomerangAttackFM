#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy

def lcr(x, l):
    y = [0 for i in range(0, len(x))]
    for i in range(0, len(x)):
        y[(i + l) % len(x)] = x[i]
    return y

def rcr(x, l):
    y = [0 for i in range(0, len(x))]
    for i in range(0, len(x)):
        y[(i - l) % len(x)] = x[i]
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

def encrypt_r0(x):
    y = [[0 for jj in range(0, 32)] for ii in range(0, 8)]
    y[0], y[1] = m0(x[0], x[1])
    y[2], y[3] = m1(x[2], x[3])
    y[4], y[5] = m0(x[4], x[5])
    y[6], y[7] = m1(x[6], x[7])

    return [y[0], y[2], y[1], y[3], y[4], y[6], y[5], y[7]]

def encrypt_r1(x):
    y = [[0 for jj in range(0, 32)] for ii in range(0, 8)]
    y[0], y[1] = m0(x[0], x[1])
    y[2], y[3] = m1(x[2], x[3])
    y[4], y[5] = m0(x[4], x[5])
    y[6], y[7] = m1(x[6], x[7])

    return [y[0], y[4], y[2], y[6], y[1], y[5], y[3], y[7]]


def decrypt_r0(x):
    z = [x[0], x[2], x[1], x[3], x[4], x[6], x[5], x[7]]

    y = [[0 for jj in range(0, 32)] for ii in range(0, 8)]
    y[0], y[1] = m0_inv(z[0], z[1])
    y[2], y[3] = m1_inv(z[2], z[3])
    y[4], y[5] = m0_inv(z[4], z[5])
    y[6], y[7] = m1_inv(z[6], z[7])

    return y

def decrypt_r1(x):
    z = [x[0], x[4], x[2], x[6], x[1], x[5], x[3], x[7]]

    y = [[0 for jj in range(0, 32)] for ii in range(0, 8)]
    y[0], y[1] = m0_inv(z[0], z[1])
    y[2], y[3] = m1_inv(z[2], z[3])
    y[4], y[5] = m0_inv(z[4], z[5])
    y[6], y[7] = m1_inv(z[6], z[7])

    return y


def pro_forward0(x):
    zero = [0 for jj in range(0, 32)]

    y0, y1 = m1_inv(copy.deepcopy(zero), copy.deepcopy(x))
    z0, z1 = m0_inv(copy.deepcopy(zero), copy.deepcopy(y0))
    z2, z3 = m1_inv(copy.deepcopy(zero), copy.deepcopy(y1))

    xx = [z0, z1, z2, z3, copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero)]
    mks = []
    for r in range(2, 14):
        mks.append(copy.deepcopy(xx))
        if ((r % 2) == 0):
            xx = copy.deepcopy(encrypt_r0(xx))
        else:
            xx = copy.deepcopy(encrypt_r1(xx))
    rks = []
    for r in range(0, len(mks)):
        if ((r % 2) == 0):
            y = copy.deepcopy([mks[r][0], mks[r][1], mks[r][2], mks[r][3]])
        else:
            y = copy.deepcopy([mks[r][4], mks[r][5], mks[r][6], mks[r][7]])
        rks.append(copy.deepcopy(y))
    return rks

def pro_forward1(x):
    zero = [0 for jj in range(0, 32)]

    y0, y1 = m0_inv(copy.deepcopy(zero), copy.deepcopy(x))
    z0, z1 = m0_inv(copy.deepcopy(y0), copy.deepcopy(zero))
    z2, z3 = m1_inv(copy.deepcopy(y1), copy.deepcopy(zero))

    xx = [z0, z1, z2, z3, copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero)]
    mks = []
    for r in range(2, 14):
        mks.append(copy.deepcopy(xx))
        if ((r % 2) == 0):
            xx = copy.deepcopy(encrypt_r0(xx))
        else:
            xx = copy.deepcopy(encrypt_r1(xx))
    rks = []
    for r in range(0, len(mks)):
        if ((r % 2) == 0):
            y = copy.deepcopy([mks[r][0], mks[r][1], mks[r][2], mks[r][3]])
        else:
            y = copy.deepcopy([mks[r][4], mks[r][5], mks[r][6], mks[r][7]])
        rks.append(copy.deepcopy(y))
    return rks

def pro_forward():
    ys = []
    for i in range(0, 32):
        x = [0 for ii in range(0, 32)]
        x[i] = 1
        y0 = pro_forward0(copy.deepcopy(x))
        y1 = pro_forward1(copy.deepcopy(x))
        ys.append(copy.deepcopy(y0))
        ys.append(copy.deepcopy(y1))
    return ys

def pro_backward0(x):
    zero = [0 for jj in range(0, 32)]

    y0, y1 = m1(copy.deepcopy(x), copy.deepcopy(zero))

    xx = [copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(y0), copy.deepcopy(zero), copy.deepcopy(y1)]
    mks = [[] for rr in range(0, 12)]
    for rr in range(0, 12):
        r = 11 - rr
        mks[r] = copy.deepcopy(xx)
        if ((r % 2) == 1):
            xx = copy.deepcopy(decrypt_r0(xx))
        else:
            xx = copy.deepcopy(decrypt_r1(xx))
    rks = []
    for r in range(0, len(mks)):
        if ((r % 2) == 0):
            y = copy.deepcopy([mks[r][0], mks[r][1], mks[r][2], mks[r][3]])
        else:
            y = copy.deepcopy([mks[r][4], mks[r][5], mks[r][6], mks[r][7]])
        rks.append(copy.deepcopy(y))
    return rks

def pro_backward1(x):
    zero = [0 for jj in range(0, 32)]

    y0, y1 = m0(copy.deepcopy(x), copy.deepcopy(zero))

    xx = [copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(zero), copy.deepcopy(y0), copy.deepcopy(zero), copy.deepcopy(y1), copy.deepcopy(zero)]
    mks = [[] for rr in range(0, 12)]
    for rr in range(0, 12):
        r = 11 - rr
        mks[r] = copy.deepcopy(xx)
        if ((r % 2) == 1):
            xx = copy.deepcopy(decrypt_r0(xx))
        else:
            xx = copy.deepcopy(decrypt_r1(xx))
    rks = []
    for r in range(0, len(mks)):
        if ((r % 2) == 0):
            y = copy.deepcopy([mks[r][0], mks[r][1], mks[r][2], mks[r][3]])
        else:
            y = copy.deepcopy([mks[r][4], mks[r][5], mks[r][6], mks[r][7]])
        rks.append(copy.deepcopy(y))
    return rks

def pro_backward():
    ys = []
    for i in range(0, 32):
        x = [0 for ii in range(0, 32)]
        x[i] = 1
        y0 = pro_backward0(copy.deepcopy(x))
        y1 = pro_backward1(copy.deepcopy(x))
        ys.append(copy.deepcopy(y0))
        ys.append(copy.deepcopy(y1))
    return ys


def extend_ks(kv):
    y = []
    for v in kv:
        y.append([v, v])
    return y

def bit_search_space():
    zero = [[0 for jj in range(0, 32)] for ii in range(0, 4)]
    search_space = []

    bks = pro_forward()
    eks = pro_backward()

    for bk in bks:
        for ek in eks:
            search_space.append(copy.deepcopy([[zero, zero], [zero, zero], extend_ks(bk), extend_ks(ek)]))

    return search_space

def search_param_bit():
    param = dict()
    param["type"] = "bit search space"
    param["thread_num"] = 1
    param["search_space"] = bit_search_space()
    return param
