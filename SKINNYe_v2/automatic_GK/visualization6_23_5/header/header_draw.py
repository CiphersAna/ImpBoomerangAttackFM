#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy
import drawpdf

def op_sc(x):
    y = [[0 for jj in range(0, len(x[0]))] for ii in range(0, len(x))]
    for i in range(0, len(x)):
        for j in range(0, len(x[0])):
            y[i][j] = 0 if x[i][j] == 0 else 2
    return y

def op_sr(x):
    y = [[0 for jj in range(0, len(x[0]))] for ii in range(0, len(x))]
    for i in range(0, len(x)):
        for j in range(0, len(x[0])):
            y[i][j] = x[i][(j - i) % len(x[0])]
    return y

def op_sr_inv(x):
    y = [[0 for jj in range(0, len(x[0]))] for ii in range(0, len(x))]
    for i in range(0, len(x)):
        for j in range(0, len(x[0])):
            y[i][j] = x[i][(j + i) % len(x[0])]
    return y

def op_mc(x):
    y = [[0 for jj in range(0, len(x[0]))] for ii in range(0, len(x))]
    m = [[1, 0, 1, 1], [1, 0, 0, 0], [0, 1, 1, 0], [1, 0, 1, 0]]
    for j in range(0, len(x[0])):
        for i in range(0, len(x)):
            v = 0
            for k in range(0, len(x)):
                if m[i][k] == 1:
                    v = v + x[k][j]
            if v >= 2:
                y[i][j] = 2
            else:
                y[i][j] = v
    return y

def op_mc_inv(x):
    y = [[0 for jj in range(0, len(x[0]))] for ii in range(0, len(x))]
    m = [[0, 1, 0, 0], [0, 1, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1]]
    for j in range(0, len(x[0])):
        for i in range(0, len(x)):
            v = 0
            for k in range(0, len(x)):
                if m[i][k] == 1:
                    v = v + x[k][j]
            if v >= 2:
                y[i][j] = 2
            else:
                y[i][j] = v
    return y

def op_ka(x, k):
    y = [[0 for jj in range(0, len(x[0]))] for ii in range(0, len(x))]
    for i in range(0, len(x)):
        for j in range(0, len(x[0])):
            if x[i][j] == 0 and k[i][j] == 0:
                y[i][j] = 0
            elif (x[i][j] == 0 and k[i][j] == 1) or (x[i][j] == 1 and k[i][j] == 0):
                y[i][j] = 1
            else:
                y[i][j] = 2
    return y

def check_zero(x):
    flag = True
    for i in range(0, 4):
        y = x[i] ^ x[i + 4] ^ x[i + 8] ^ x[i + 12]
        if y != 0:
            flag = False
            break
    return flag

def check_value(x, v):
    flag = True
    for i in range(0, 4):
        y = x[i] ^ x[i + 4] ^ x[i + 8] ^ x[i + 12]
        if y != v[i]:
            flag = False
            break
    return flag

def derive_rk(x):
    y = [[[0 for kk in range(0, 4)] for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 2):
        for j in range(0, 4):
            if len(x[i][j]) != 0:
                for k in range(0, 4):
                    y[i][j][k] = x[i][j][k] ^ x[i][j][k + 4] ^ x[i][j][k + 8] ^ x[i][j][k + 12]
    yy = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 4):
            if y[i][j] != [0, 0, 0, 0]:
                yy[i][j] = 1
    return y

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

def v_forward(vv):
    s = []
    for v in range(0, 65536):
        x0 = [((v >> i) & 0x1) for i in range(0, 16)]
        x1 = lfsr_forward(x0)
        x2 = lfsr_forward(x1)
        x3 = lfsr_forward(x2)
        if check_zero(x0) and check_zero(x1) and check_zero(x2) and check_value(x3, vv):
            s = x3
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

def v_backward(vv):
    s = []
    for v in range(0, 65536):
        x0 = [((v >> i) & 0x1) for i in range(0, 16)]
        x1 = lfsr_backward(x0)
        x2 = lfsr_backward(x1)
        x3 = lfsr_backward(x2)
        if check_zero(x0) and check_zero(x1) and check_zero(x2) and check_value(x3, vv):
            s = x3
    return s

def propagation_forward1r(x):
    y = [[[] for jj in range(0, 4)] for ii in range(0, 4)]
    pt = [9, 15, 8, 13, 10, 14, 12, 11, 0, 1, 2, 3, 4, 5, 6, 7]
    xx = [[[] for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 2):
        for j in range(0, 4):
            if len(x[i][j]) != 0:
                xx[i][j] = lfsr_forward(x[i][j])
    for i in range(2, 4):
        for j in range(0, 4):
            xx[i][j] = x[i][j]
    for i in range(0, 16):
        j = pt[i]
        y[i // 4][i % 4] = xx[j // 4][j % 4]
    return y

def propagation_forward(x, rounds):
    y = copy.deepcopy(x)
    rks = []
    for r in range(0, rounds):
        rk = derive_rk(y)
        rks.append(copy.deepcopy(rk))
        y = copy.deepcopy(propagation_forward1r(y))
    return rks

def propagation_backward1r(x):
    y = [[[] for jj in range(0, 4)] for ii in range(0, 4)]
    pt = [9, 15, 8, 13, 10, 14, 12, 11, 0, 1, 2, 3, 4, 5, 6, 7]
    xx = [[[] for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 2):
        for j in range(0, 4):
            if len(x[i][j]) != 0:
                xx[i][j] = lfsr_backward(x[i][j])
    for i in range(2, 4):
        for j in range(0, 4):
            xx[i][j] = x[i][j]
    for i in range(0, 16):
        j = pt[i]
        y[j // 4][j % 4] = xx[i // 4][i % 4]
    return y

def propagation_backward(x, rounds):
    y = copy.deepcopy(x)
    rks = []
    for r in range(0, rounds):
        rk = derive_rk(y)
        rks.append(copy.deepcopy(rk))
        y = copy.deepcopy(propagation_backward1r(y))
    return rks

def state2str(s):
    ss = ""
    for i in range(0, 2):
        for j in range(0, 4):
            v = (s[i][j][3] << 3) ^ (s[i][j][2] << 2) ^ (s[i][j][1] << 1) ^ (s[i][j][0] << 0)
            ss += hex(v)[2:]
    return ss

def upk_trail():
    x = [[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
            [[0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0]],
            [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
            [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]]
    y = [[[] for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 2):
        for j in range(0, 4):
            if x[i][j] != [0, 0, 0, 0]:
                y[i][j] = v_forward(x[i][j])
    # 0, 1, 2, 3, 4, 5, 6, 7, 8, rounds = 9
    brks = propagation_backward(y, 15)

    bk = dict()
    bk["k0"] = brks[14]
    bk["k1"] = brks[13]
    bk["k2"] = brks[12]
    bk["k3"] = brks[11]
    bk["k4"] = brks[10]
    bk["k5"] = brks[9]
    bk["k6"] = brks[8]
    bk["k7"] = brks[7]
    bk["k8"] = brks[6]
    bk["k9"] = brks[5]
    bk["k10"] = brks[4]
    bk["k11"] = brks[3]
    bk["k12"] = brks[2]
    bk["k13"] = brks[1]
    bk["k14"] = brks[0]

    return bk

def get_kv(k):
    kk = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 4):
            kk[i][j] = (k[i][j][3] << 3) ^ (k[i][j][2] << 2) ^ (k[i][j][1] << 1) ^ (k[i][j][0] << 0)
            kk[i][j] = 1 if kk[i][j] > 0 else 0
    return kk


def sr_mc(k):
    m = [[1, 0, 1, 1], [1, 0, 0, 0], [0, 1, 1, 0], [1, 0, 1, 0]]

    kk = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 4):
            kk[i][j] = (k[i][j][3] << 3) ^ (k[i][j][2] << 2) ^ (k[i][j][1] << 1) ^ (k[i][j][0] << 0)

    srkk = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 4):
            srkk[i][j] = kk[i][(j - i) % 4]

    mckk = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 4):
            for t in range(0, 4):
                mckk[i][j] = mckk[i][j] ^ (m[i][t] * srkk[t][j])
            if mckk[i][j] > 0:
                mckk[i][j] = 1
            else:
                mckk[i][j] = 0
    return mckk


def get_bv():
    bk = upk_trail()
    bv = dict()
    x = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    bv["x7"] = x 
    for rr in range(0, 1):
        r = 6 - rr
        bv["w{}".format(r)] = op_mc_inv(bv["x{}".format(r + 1)])
        bv["z{}".format(r)] = op_sr_inv(bv["w{}".format(r)])
        bv["y{}".format(r)] = op_ka(bv["z{}".format(r)], get_kv(bk["k{}".format(r)]))
        bv["x{}".format(r)] = op_sc(bv["y{}".format(r)])
        bv["k{}".format(r)] = get_kv(bk["k{}".format(r)])

    for rr in range(1, 7):
        r = 6 - rr
        bv["w{}".format(r)] = op_ka(bv["x{}".format(r + 1)], sr_mc(bk["k{}".format(r)]))
        bv["z{}".format(r)] = op_mc_inv(bv["w{}".format(r)])
        bv["y{}".format(r)] = op_sr_inv(bv["z{}".format(r)])
        bv["x{}".format(r)] = op_sc(bv["y{}".format(r)])
        bv["k{}".format(r)] = sr_mc(bk["k{}".format(r)])

    return bv


def draw_header():
    bv = get_bv()

    statement = ""
    statement += drawpdf.draw_header()
    bcolor = ["white", "red", "lightgray"]

    for r in range(0, 6):
        h = -6 * r + 2
        statement += drawpdf.draw_state(0, h, bv["x{}".format(r)], bcolor, "($\\Delta X_{01}^{" + "{}".format(r) + "}, \\Delta X_{23}^{" + "{}".format(r) + "}$)", "$SC$")
        statement += drawpdf.draw_state(6, h, bv["y{}".format(r)], bcolor, "($\\Delta Y_{01}^{" + "{}".format(r) + "}, \\Delta Y_{23}^{" + "{}".format(r) + "}$)", "$SR$")
        statement += drawpdf.draw_state(11.7, h, bv["z{}".format(r)], bcolor, "($\\Delta Z'^{" + "{}".format(r) + "}_{01}, \\Delta Z'^{" + "{}".format(r) + "}_{23}$)", "$MC$")
        statement += drawpdf.draw_state(18.3, h, bv["w{}".format(r)], bcolor, "($\\Delta W'^{" + "{}".format(r) + "}_{01}, \\Delta W'^{" + "{}".format(r) + "}_{23}$)", "$\\oplus$")
        statement += drawpdf.draw_state(25, h + 2, bv["k{}".format(r)], bcolor, "($\\Delta STK'^{" + "{}".format(r) + "}_{01}, \\Delta STK'^{" + "{}".format(r) + "}_{23}$)", "")
        statement += drawpdf.draw_state(32, h, bv["x{}".format(r + 1)], bcolor, "($\\Delta X_{01}^{" + "{}".format(r + 1) + "}, \\Delta X_{23}^{" + "{}".format(r + 1) + "}$)", "")

    for r in range(6, 7):
        h = -6 * r
        statement += drawpdf.draw_state(0, h, bv["x{}".format(r)], bcolor, "($\\Delta X_{01}^{" + "{}".format(r) + "}, \\Delta X_{23}^{" + "{}".format(r) + "}$)", "$SC$")
        statement += drawpdf.draw_state(6, h, bv["y{}".format(r)], bcolor, "($\\Delta Y_{01}^{" + "{}".format(r) + "}, \\Delta Y_{23}^{" + "{}".format(r) + "}$)", "$\\oplus$")
        statement += drawpdf.draw_state(13, h + 2, bv["k{}".format(r)], bcolor, "($\\Delta STK^{" + "{}".format(r) + "}_{01}, \\Delta STK^{" + "{}".format(r) + "}_{23}$)", "")
        statement += drawpdf.draw_state(20, h, bv["z{}".format(r)], bcolor, "($\\Delta Z_{01}^{" + "{}".format(r) + "}, \\Delta Z_{23}^{" + "{}".format(r) + "}$)", "$SR$")
        statement += drawpdf.draw_state(26, h, bv["w{}".format(r)], bcolor, "($\\Delta W_{01}^{" + "{}".format(r) + "}, \\Delta W_{23}^{" + "{}".format(r) + "}$)", "$MC$")
        statement += drawpdf.draw_state(32, h, bv["x{}".format(r + 1)], bcolor, "($\\Delta X_{01}^{" + "{}".format(r + 1) + "}, \\Delta X_{23}^{" + "{}".format(r + 1) + "}$)", "")

    statement += drawpdf.draw_trailer()
    drawpdf.run(statement, "header")

if __name__ == "__main__":
    draw_header()
