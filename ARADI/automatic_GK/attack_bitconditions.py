#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy
import attack_trails
import attack_vars
import attack_bs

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

def lbox(x, a, b, c):
    xl = copy.deepcopy(x[0 : 16])
    xu = copy.deepcopy(x[16 : 32])
    xua = lcr(xu, a)
    xlc = lcr(xl, c)
    xla = lcr(xl, a)
    xub = lcr(xu, b)
    yl = [[] for ii in range(0, 16)]
    yu = [[] for ii in range(0, 16)]
    for i in range(0, 16):
        yl[i] = [xl[i], xla[i], xub[i]]
        yu[i] = [xu[i], xua[i], xlc[i]]
    return yl + yu

def declare_var(name, state=0):
    return attack_vars.attack_var(name, state)

def declare_vars(name, diff):
    var = []
    for i in range(0, len(diff)):
        var.append(declare_var(name + "_{}".format(i), diff[i]))
    return var

def build_relation_addk(x, k, y):
    for i in range(0, len(x)):
        y[i].set_related_var([x[i]], 1)
        y[i].set_guess_key([k[i]])

def build_relation_sbox(y, z):
    for i in range(0, len(y)):
        z[i].set_related_var([y[i]], 1)

def build_relation_lbox(z, x, a, b, c):
    zz = lbox(z, a, b, c)
    for i in range(0, len(x)):
        x[i].set_related_var(zz[i], len(zz[i]))

# enc: y --> z 
def bit_condition_sbox(y, z):
    bcs = []
    for i in range(0, len(y)):
        if y[i].state == 1 and z[i].state == 2:
            bcs.append(y[i])
    return bcs

# enc: x --> y
def bit_condition_lbox(x, y):
    bcs = []

    for i in range(0, len(x)):
        if x[i].state != 2:
            for j in range(0, len(x[i].related_var)):
                if ((x[i].related_var)[j].state) == 2:
                    bcs.append(x[i])
                    break
    return bcs

def all_key_of_var(var):
    all_keys = []
    if var.related_var_len == 0:
        for k in var.guess_key:
            all_keys.append(k.name)
        for rv in var.related_var:
            nks = all_key_of_var(rv)
            for k in nks:
                if k not in all_keys:
                    all_keys.append(k)
    return all_keys

def s128tos32(x):
    y = [0 for ii in range(0, 32)]
    for i in range(0, 32):
        if x[0][i] == 2:
            y[i] = 2
        elif (x[0][i] + x[1][i] + x[2][i] + x[3][i]) == 0:
            y[i] = 0
        else:
            y[i] = 1
    return y

def tbuild_relation(lk):
    lt = attack_trails.lower_trails(lk)
    bcs = []

    x16 = declare_vars("x_16", s128tos32(lt["x16"]))
    k16 = declare_vars("k_16", s128tos32(lt["k16"]))
    z15 = declare_vars("z_15", s128tos32(lt["z15"]))
    build_relation_addk(x16, k16, z15)

    # pre-guess dx15[1], then dy15[1] dy15[10] dy15[31] are known
    dy15 = s128tos32(lt["y15"])
    dy15[1] = 1
    dy15[10] = 1
    dy15[31] = 1
    dx15 = s128tos32(lt["x15"])
    dx15[1] = 1

    y15 = declare_vars("y_15", dy15)
    build_relation_sbox(z15, y15)

    x15 = declare_vars("x_15", dx15)
    build_relation_lbox(y15, x15, 9, 4, 14)
    k15 = declare_vars("k_15", s128tos32(lt["k15"]))

    z14 = declare_vars("z_14", s128tos32(lt["z14"]))
    build_relation_addk(x15, k15, z14)
    y14 = declare_vars("y_14", s128tos32(lt["y14"]))
    build_relation_sbox(z14, y14)
    x14 = declare_vars("x_14", s128tos32(lt["x14"]))
    build_relation_lbox(y14, x14, 10, 9, 11)
    k14 = declare_vars("k_14", s128tos32(lt["k14"]))

    z13 = declare_vars("z_13", s128tos32(lt["z13"]))
    build_relation_addk(x14, k14, z13)
    y13 = declare_vars("y_13", s128tos32(lt["y13"]))
    build_relation_sbox(z13, y13)

    bc = bit_condition_sbox(y15, z15)
    bcs += bc
    bc = bit_condition_lbox(x15, y15)
    bcs += bc
    bc = bit_condition_sbox(y14, z14)
    bcs += bc
    bc = bit_condition_lbox(x14, y14)
    bcs += bc
    bc = bit_condition_sbox(y13, z13)
    bcs += bc

    return bcs

def get_known_var_keys(lk):
    bcs = tbuild_relation(lk)
    var_keys = dict()

    for bc in bcs:
        keys = []
        for v in bc.related_var:
            if v.state == 2:
                key = all_key_of_var(v)
                for k in key:
                    if k not in keys:
                        keys.append(k)
        var_keys[bc.name] = copy.deepcopy(keys)
        print(bc.name)
        print(keys)
        print("\n")
    print(var_keys)

    return var_keys

if __name__ == "__main__":
    lk = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

    get_known_var_keys(lk)
