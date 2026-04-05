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

def lok_trail():
    x = [[[0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0]],
            [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
            [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
            [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]]
    y = [[[] for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 2):
        for j in range(0, 4):
            if x[i][j] != [0, 0, 0, 0]:
                y[i][j] = v_backward(x[i][j])
    # 0, 1, 2, 3, 4, 5, 6, 7, 8, rounds = 9
    frks = propagation_forward(y, 14)
    brks = propagation_backward(y, 21)

    fk = dict()
    fk["k21"] = frks[1]
    fk["k22"] = frks[2]
    fk["k23"] = frks[3]
    fk["k24"] = frks[4]
    fk["k25"] = frks[5]
    fk["k26"] = frks[6]
    fk["k27"] = frks[7]
    fk["k28"] = frks[8]
    fk["k29"] = frks[9]
    fk["k30"] = frks[10]
    fk["k31"] = frks[11]
    fk["k32"] = frks[12]
    fk["k33"] = frks[13]

    fk["k20"] = brks[0]
    fk["k19"] = brks[1]
    fk["k18"] = brks[2]
    fk["k17"] = brks[3]
    fk["k16"] = brks[4]
    fk["k15"] = brks[5]
    fk["k14"] = brks[6]
    fk["k13"] = brks[7]
    fk["k12"] = brks[8]
    fk["k11"] = brks[9]
    fk["k10"] = brks[10]
    fk["k9"] = brks[11]
    fk["k8"] = brks[12]
    fk["k7"] = brks[13]
    fk["k6"] = brks[14]
    fk["k5"] = brks[15]
    fk["k4"] = brks[16]
    fk["k3"] = brks[17]
    fk["k2"] = brks[18]
    fk["k1"] = brks[19]
    fk["k0"] = brks[20]

    return fk


def get_kv(k):
    kk = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    for i in range(0, 4):
        for j in range(0, 4):
            kk[i][j] = (k[i][j][3] << 3) ^ (k[i][j][2] << 2) ^ (k[i][j][1] << 1) ^ (k[i][j][0] << 0)
            kk[i][j] = 1 if kk[i][j] > 0 else 0
    return kk

def get_ev():
    ek = lok_trail()
    ev = dict()
    ev["y{}".format(28)] = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    ev["z{}".format(28)] = op_ka(ev["y{}".format(28)], get_kv(ek["k{}".format(28)]))
    ev["w{}".format(28)] = op_sr(ev["z{}".format(28)])
    ev["x{}".format(29)] = op_mc(ev["w{}".format(28)])
    ev["x{}".format(28)] = op_sc(ev["y{}".format(28)])
    ev["k{}".format(28)] = get_kv(ek["k{}".format(28)])


    for r in range(29, 34):
        ev["y{}".format(r)] = op_sc(ev["x{}".format(r)])
        ev["z{}".format(r)] = op_ka(ev["y{}".format(r)], get_kv(ek["k{}".format(r)]))
        ev["w{}".format(r)] = op_sr(ev["z{}".format(r)])
        ev["x{}".format(r + 1)] = op_mc(ev["w{}".format(r)])
        ev["k{}".format(r)] = get_kv(ek["k{}".format(r)])

    for r in [27, 26, 25, 24, 23, 22, 21, 20]:
        ev["w{}".format(r)] = op_mc_inv(ev["x{}".format(r + 1)])
        ev["z{}".format(r)] = op_sr_inv(ev["w{}".format(r)])
        ev["y{}".format(r)] = op_ka(ev["z{}".format(r)], get_kv(ek["k{}".format(r)]))
        ev["x{}".format(r)] = op_sc(ev["y{}".format(r)])
        ev["k{}".format(r)] = get_kv(ek["k{}".format(r)])
    return ev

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

# type = 1: <= 3
# type = 2: > 3
# type = 3: sbox
def vpropagate(rou, pos, ev, tp):
    vs = []
    if tp == 1:
        x = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        y = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        z = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        w = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        w[pos // 4][pos % 4] = "d"
        mm = ev["x{}".format(rou + 1)]
        x1 = propagate_mc(w, mm)
    else:
        x = [["" for jj in range(0, 4)] for ii in range(0, 4)]
        x[pos // 4][pos % 4] = "d"
        y = propagate_sc(x)
        z = y
        w = propagate_sr(z)
        mm = ev["x{}".format(rou + 1)]
        x1 = propagate_mc(w, mm)
    vs.append(copy.deepcopy([x, y, z, w, x1]))
    
    for r in range(rou + 1, 34):
        x = x1
        y = propagate_sc(x)
        z = y
        w = propagate_sr(z)
        mm = ev["x{}".format(rou + 1)]
        x1 = propagate_mc(w, mm)
        vs.append(copy.deepcopy([x, y, z, w, x1]))

    rks = []
    for r in range(0, len(vs)):
        rrk = []
        kps = vs[r][1]
        for i in range(0, 8):
            if kps[i // 4][i % 4] == "v" and (i not in rrk):
                rrk.append(i)
        
        if len(rrk) != 0:
            rks.append(rrk)
    return rks

def trans2rk(k):
    var = []
    for rr in range(0, len(k)):
        for i in range(0, len(k[rr])):
            r = 34 - len(k) + rr
            var.append("k_{}_{}".format(r, k[rr][i]))
    return var

def trailer_bc():
    ev = get_ev()
    var_keys = dict()

    var_keys["w_32_12"] = trans2rk(vpropagate(32, 12, ev, 1))
    var_keys["w_32_5"] = trans2rk(vpropagate(32, 5, ev, 1))
    var_keys["w_32_6"] = trans2rk(vpropagate(32, 6, ev, 1))
    var_keys["w_32_11"] = trans2rk(vpropagate(32, 7, ev, 1))

    var_keys["w_31_12"] = trans2rk(vpropagate(31, 12, ev, 1))
    var_keys["w_31_6"] = trans2rk(vpropagate(31, 6, ev, 1))
    var_keys["w_31_11"] = trans2rk(vpropagate(31, 11, ev, 1))
    var_keys["w_31_15"] = trans2rk(vpropagate(31, 15, ev, 1))

    var_keys["w_30_6"] = trans2rk(vpropagate(30, 6, ev, 1))
    var_keys["w_30_7"] = trans2rk(vpropagate(30, 7, ev, 1))
    var_keys["w_30_15"] = trans2rk(vpropagate(30, 15, ev, 1))

    var_keys["w_29_7"] = trans2rk(vpropagate(29, 7, ev, 1))
    var_keys["w_29_15"] = trans2rk(vpropagate(29, 15, ev, 1))

    var_keys["x_29_3"] = trans2rk(vpropagate(29, 3, ev, 3))
    var_keys["x_29_7"] = trans2rk(vpropagate(29, 7, ev, 3))
    var_keys["x_29_15"] = trans2rk(vpropagate(29, 15, ev, 3))

    print(var_keys)

if __name__ == "__main__":
    trailer_bc()
