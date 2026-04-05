#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy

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

def get_bv():
    bk = upk_trail()
    bv = dict()
    x = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    bv["x7"] = x
    for rr in range(0, 7):
        r = 6 - rr
        bv["w{}".format(r)] = op_mc_inv(bv["x{}".format(r + 1)])
        bv["z{}".format(r)] = op_sr_inv(bv["w{}".format(r)])
        bv["y{}".format(r)] = op_ka(bv["z{}".format(r)], get_kv(bk["k{}".format(r)]))
        bv["x{}".format(r)] = op_sc(bv["y{}".format(r)])
        bv["k{}".format(r)] = get_kv(bk["k{}".format(r)])

    for r in range(7, 15):
        bv["y{}".format(r)] = op_sc(bv["x{}".format(r)])
        bv["z{}".format(r)] = op_ka(bv["y{}".format(r)], get_kv(bk["k{}".format(r)]))
        bv["w{}".format(r)] = op_sr(bv["z{}".format(r)])
        bv["x{}".format(r + 1)] = op_mc(bv["w{}".format(r)])
        bv["k{}".format(r)] = get_kv(bk["k{}".format(r)])
    return bv

def propagate_sc(x):
    y = copy.deepcopy(x)
    for i in range(0, 4):
        for j in range(0, 4):
            if x[i][j] == "d":
                y[i][j] = "v"
    return y

def propagate_sr(x):
    return op_sr(x)

def propagate_sr_inv(x):
    return op_sr_inv(x)

def propagate_mc_base(x, vy, m):
    y = [["" for jj in range(0, 4)] for ii in range(0, 4)]
    for j in range(0, 4):
        for i in range(0, 4):
            if x[i][j] == "v":
                for i1 in range(0, 4):
                    if m[i][i1] == 1:
                        y[i1][j] = "v"
    for j in range(0, 4):
        for i in range(0, 4):
            if x[i][j] == "d":
                for i1 in range(0, 4):
                    if (m[i][i1] == 1) and (vy[i1][j] == 2) and (y[i1][j] == ""):
                        y[i1][j] = "d"
    return y

def propagate_mc_inv(x, vy):
    m = [[1, 0, 1, 1], [1, 0, 0, 0], [0, 1, 1, 0], [1, 0, 1, 0]]
    return propagate_mc_base(x, vy, m)

def propagate_mc(x, vy):
    m = [[0, 1, 0, 0], [0, 1, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1]]
    return propagate_mc_base(x, vy, m)

def vpropagate(rou, pos, bv, tp):
    vs = []
    if tp == 1:
        x1 = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        w = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        w[pos // 4][pos % 4] = "d"
        mm = bv["w{}".format(rou)]
        z = propagate_mc_inv(w, mm)
        y = propagate_sr_inv(copy.deepcopy(z))
        x = propagate_sc(y)
    elif tp == 2:
        x1 = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        x1[pos // 4][pos % 4] = "d"
        mm = bv["w{}".format(rou - 1)]
        w = propagate_mc_inv(x1, mm)
        z = propagate_sr_inv(copy.deepcopy(w))
        y = z
        x = propagate_sc(y)
    else:
        x1 = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        w = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        z = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        y = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        y[pos // 4][pos % 4] = "d"
        x = propagate_sc(y)
    vs.append(copy.deepcopy([x, y, z, w, x1]))
    remain_rounds = rou - 1 if tp == 2 else rou
    for rr in range(0, remain_rounds):
        r = remain_rounds - 1 - rr
        if r > 5:
            x1 = x
            mm = bv["w{}".format(r)]
            w = propagate_mc_inv(x1, mm)
            z = propagate_sr_inv(copy.deepcopy(w))
            y = z
            x = propagate_sc(y)
        else:
            x1 = x
            w = x1
            mm = bv["w{}".format(r)]
            z = propagate_mc_inv(w, mm)
            y = propagate_sr_inv(copy.deepcopy(z))
            x = propagate_sc(y)
        vs.append(copy.deepcopy([x, y, z, w, x1]))

    rks = []
    kmap = [[0, 1, 2, 3], [0, 1, 2, 3], [7, 4, 5, 6], [0, 1, 2, 3]]
    for rr in range(0, len(vs)):
        r = len(vs) - 1 - rr
        rrk = []
        if r > 5:
            kps = vs[rr][1]
            for i in range(0, 8):
                if kps[i // 4][i % 4] == "v" and (i not in rrk):
                    rrk.append(i)
        else:
            kps = vs[rr][3]
            for i in range(0, 16):
                if kps[i // 4][i % 4] == "v" and (kmap[i // 4][i % 4] not in rrk):
                    rrk.append(kmap[i // 4][i % 4])
        if len(rrk) != 0:
            rks.append(rrk)
    return rks

def trans2rk(k):
    var = []
    for rr in range(0, len(k)):
        r = len(k) - 1 - rr
        for i in range(0, len(k[rr])):
            var.append("k_{}_{}".format(r, k[rr][i]))
    return var


def header_bc():
    bv = get_bv()
    var_keys = dict()

    var_keys["w_1_1"] = trans2rk(vpropagate(1, 1, bv, 1))
    var_keys["w_1_11"] = trans2rk(vpropagate(1, 11, bv, 1))
    var_keys["w_1_15"] = trans2rk(vpropagate(1, 15, bv, 1))
 
    var_keys["w_2_0"] = trans2rk(vpropagate(2, 0, bv, 1))
    var_keys["w_2_2"] = trans2rk(vpropagate(2, 2, bv, 1))
    var_keys["w_2_8"] = trans2rk(vpropagate(2, 8, bv, 1))
    var_keys["w_2_10"] = trans2rk(vpropagate(2, 10, bv, 1))
    var_keys["w_2_15"] = trans2rk(vpropagate(2, 15, bv, 1))

    var_keys["w_3_1"] = trans2rk(vpropagate(3, 1, bv, 1))
    var_keys["w_3_3"] = trans2rk(vpropagate(3, 3, bv, 1))
    var_keys["w_3_9"] = trans2rk(vpropagate(3, 9, bv, 1))
    var_keys["w_3_11"] = trans2rk(vpropagate(3, 11, bv, 1))

    var_keys["y_4_7"] = trans2rk(vpropagate(4, 7, bv, 3))
    var_keys["w_4_2"] = trans2rk(vpropagate(4, 2, bv, 1))
    var_keys["w_4_10"] = trans2rk(vpropagate(4, 10, bv, 1))

    var_keys["y_6_1"] = trans2rk(vpropagate(6, 1, bv, 3))

    print(var_keys)

if __name__ == "__main__":
    header_bc()
