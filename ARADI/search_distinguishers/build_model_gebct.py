#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy
import subprocess

def hex2binstr(x, length):
    binstr = "0bin"
    for i in range(0, length):
        binstr += str((x >> (length - 1 - i)) & 0x1)
    return binstr

def sbox_single(x, y):
    xx = "@".join([x[3], x[2], x[1], x[0]])
    yy = "@".join([y[3], y[2], y[1], y[0]])

    sbox = [0, 1, 2, 3, 4, 13, 15, 6, 8, 11, 5, 14, 12, 7, 10, 9]

    s = hex2binstr(sbox[0], 4)
    for i in range(1, len(sbox)):
        in_value = hex2binstr(i, 4)
        out_value = hex2binstr(sbox[i], 4)
        s = "(IF {} = {} THEN {} ELSE {} ENDIF)".format(xx, in_value, out_value, s)
    s = ["{} = {}".format(yy, s)]
    return s

def sbox_gebct(alpha, beta, x, y):
    statement = []
    for i in range(0, 4):
        statement += sbox_single(x[i], y[i])
    for i in range(0, 4):
        statement += ["BVXOR({}, {}) = {}".format(x[0][i], x[1][i], alpha[0][i])]
        statement += ["BVXOR({}, {}) = {}".format(x[1][i], x[2][i], alpha[1][i])]
        statement += ["BVXOR({}, {}) = {}".format(x[2][i], x[3][i], alpha[2][i])]
        statement += ["BVXOR({}, {}) = {}".format(x[0][i], x[3][i], alpha[3][i])]

        statement += ["BVXOR({}, {}) = {}".format(y[0][i], y[1][i], beta[0][i])]
        statement += ["BVXOR({}, {}) = {}".format(y[1][i], y[2][i], beta[1][i])]
        statement += ["BVXOR({}, {}) = {}".format(y[2][i], y[3][i], beta[2][i])]
        statement += ["BVXOR({}, {}) = {}".format(y[0][i], y[3][i], beta[3][i])]
    return statement

def get_column(alpha, j):
    beta = []
    for t in range(0, 4):
        y = []
        for i in range(0, 4):
            y.append(alpha[t][i][j])
        beta.append(copy.deepcopy(y))
    return beta

def sbox_layer(alpha, beta, x, y):
    statement = []
    for j in range(0, 32):
        alphai = get_column(alpha, j)
        betai = get_column(beta, j)
        xi = get_column(x, j)
        yi = get_column(y, j)
        statement += sbox_gebct(alphai, betai, xi, yi)
    return statement

def left_shift(x, p):
    y = ["" for i in range(0, len(x))]
    for i in range(0, len(x)):
        y[(i + p) % len(x)] = x[i]
    return y

def lbox_single(x, y, a, b, c):
    xl = x[0 : 16]
    xu = x[16 : 32]
    yl = y[0 : 16]
    yu = y[16 : 32]

    xua = left_shift(xu, a)
    xlc = left_shift(xl, c)
    xla = left_shift(xl, a)
    xub = left_shift(xu, b)

    statement = []
    for i in range(0, 16):
        statement.append("{} = BVXOR({}, BVXOR({}, {}))".format(yl[i], xl[i], xla[i], xub[i]))
    for i in range(0, 16):
        statement.append("{} = BVXOR({}, BVXOR({}, {}))".format(yu[i], xu[i], xua[i], xlc[i]))

    return statement

def lbox_layer(x, y, a, b, c):
    statement = []
    for i in range(0, 4):
        statement += lbox_single(x[i], y[i], a, b, c)
    return statement

def lbox_layer_mfold(x, y, a, b, c, m):
    statement = []
    for i in range(0, m):
        statement += lbox_layer(x[i], y[i], a, b, c)
    return statement

def xor2_layer(x, y, z):
    statement = []
    for i in range(0, 4):
        for j in range(0, 32):
            s = "{} = BVXOR({}, {})".format(z[i][j], x[i][j], y[i][j])
            statement.append(s)
    return statement

def xor2_layer_mfold(x, y, z, m):
    statement = []
    for i in range(0, m):
        statement += xor2_layer(x[i], y[i], z[i])
    return statement

def var_declare(var_name, r, wn):
    return [["{}_{}_{}_{}".format(var_name, r, i, j) for j in range(0, 32)] for i in range(0, wn)]

def var_declare_mfold(var_name, r, m, wn):
    v = []
    for i in range(0, m):
        v.append(var_declare("{}{}".format(var_name, i), r, wn))
    return v

def header(all_var):
    statement = ""
    for var in all_var:
        for l in range(0, len(var)):
            for i in range(0, len(var[l])):
                substatement = ", ".join(var[l][i])
                statement += "{} : BITVECTOR(1);\n".format(substatement)
    return statement

def trailer():
    return "QUERY(FALSE);\nCOUNTEREXAMPLE;"

def set_diff_in(alpha, b):
    statement = []
    for i in range(0, 4):
        for j in range(0, 32):
            statement.append("{} = 0bin{}".format(alpha[0][i][j], b[0][i][j]))
            statement.append("{} = 0bin{}".format(alpha[2][i][j], b[1][i][j]))
    return statement

def set_diff_out(beta, e):
    statement = []
    for i in range(0, 4):
        for j in range(0, 32):
            statement.append("{} = 0bin{}".format(beta[1][i][j], e[0][i][j]))
            statement.append("{} = 0bin{}".format(beta[3][i][j], e[1][i][j]))
    return statement

def set_diff_kin(x, b):
    statement = []
    for i in range(0, 4):
        for j in range(0, 32):
            statement.append("{} = 0bin{}".format(x[0][i][j], b[0][i][j]))
            statement.append("{} = 0bin{}".format(x[2][i][j], b[1][i][j]))
    return statement

def set_diff_kinr(x, b):
    statement = []
    for i in range(0, len(x)):
        statement += set_diff_kin(x[i], b[i])
    return statement

def set_diff_kout(x, e):
    statement = []
    for i in range(0, 4):
        for j in range(0, 32):
            statement.append("{} = 0bin{}".format(x[1][i][j], e[0][i][j]))
            statement.append("{} = 0bin{}".format(x[3][i][j], e[1][i][j]))
    return statement

def set_diff_koutr(x, e):
    statement = []
    for i in range(0, len(x)):
        statement += set_diff_kout(x[i], e[i])
    return statement

def body(r_begin, r_end, b, e, bk, ek, m):
    statement = []
    all_var = []

    key_var = []
    for r in range(r_begin, r_end + 1):
        key_var.append(var_declare_mfold("k", r, m, 4))
    all_var += copy.deepcopy(key_var)

    sp = [[11, 8, 14], [10, 9, 11], [9, 4, 14], [8, 9, 7]]

    x = var_declare_mfold("x", r_begin, m, 4)
    b_var = copy.deepcopy(x)
    all_var.append(copy.deepcopy(x))
    for r in range(r_begin, r_end):
        y = var_declare_mfold("y", r, m, 4)
        all_var.append(copy.deepcopy(y))
        statement += xor2_layer_mfold(x, key_var[r - r_begin], y, m)

        z = var_declare_mfold("z", r, m, 4)
        all_var.append(copy.deepcopy(z))
        ty = var_declare_mfold("ty", r, m, 4)
        all_var.append(copy.deepcopy(ty))
        tz = var_declare_mfold("tz", r, m, 4)
        all_var.append(copy.deepcopy(tz))
        statement += sbox_layer(y, z, ty, tz)

        x1 = var_declare_mfold("x", r + 1, m, 4)
        all_var.append(copy.deepcopy(x1))
        statement += lbox_layer_mfold(z, x1, sp[r % 4][0], sp[r % 4][1], sp[r % 4][2], m)
        x = copy.deepcopy(x1)

    y = var_declare_mfold("y", r_end, m, 4)
    all_var.append(copy.deepcopy(y))
    statement += xor2_layer_mfold(x, key_var[r_end - r_begin], y, m)
    e_var = copy.deepcopy(y)

    statement += set_diff_in(b_var, b)
    statement += set_diff_out(e_var, e)

    statement += set_diff_kinr(key_var, bk[r_begin: (r_end + 1)])
    statement += set_diff_koutr(key_var, ek[r_begin: (r_end + 1)])

    return statement, all_var

def build_model(r_begin, r_end, b, e, bk, ek, m):
    statement = ""

    bst, all_var = body(r_begin, r_end, b, e, bk, ek, m)

    statement += header(all_var)
    for st in bst:
        statement += "ASSERT({});\n".format(st)
    statement += trailer()
    return statement

def build_model2file(r_begin, r_end, b, e, bk, ek, m, solve_file):
    statement = build_model(r_begin, r_end, b, e, bk, ek, m)

    f = open(solve_file, "w")
    f.write(statement)
    f.close()

################################################################

def verify_sbox_single(x, y):
    sbox = [0, 1, 2, 3, 4, 13, 15, 6, 8, 11, 5, 14, 12, 7, 10, 9]
    xx = (x[3] << 3) ^ (x[2] << 2) ^ (x[1] << 1) ^ x[0]
    yy = (y[3] << 3) ^ (y[2] << 2) ^ (y[1] << 1) ^ y[0]
    flag = True if sbox[xx] == yy else False
    return flag

def verify_sbox_layer(x, y):
    flag = True
    for i in range(0, 32):
        xx = [x[0][i], x[1][i], x[2][i], x[3][i]]
        yy = [y[0][i], y[1][i], y[2][i], y[3][i]]
        if not verify_sbox_single(xx, yy):
            flag = False
            break
    return flag

def verify_sbox_layer_mfold(x, y, m):
    flag = True
    for i in range(0, m):
        if not verify_sbox_layer(x[i], y[i]):
            flag = False
            break
    return flag


def lcr(x, l):
    y = [0 for i in range(0, 16)]
    for i in range(0, len(x)):
        y[(i + l) % 16] = x[i]
    return y

def lcr_mfold(x, l, m):
    y = []
    for i in range(0, m):
        y.append(lcr(x[i], l))
    return y

def verify_lbox_single(x, y, a, b, c):
    flag = True
    xu = x[16 : 32]
    xl = x[0 : 16]

    xua = lcr(xu, a)
    xlc = lcr(xl, c)
    xla = lcr(xl, a)
    xub = lcr(xu, b)

    yu = y[16 : 32]
    yl = y[0 : 16]

    for i in range(0, 16):
        if ((xl[i] ^ xla[i] ^ xub[i]) != yl[i]) or ((xua[i] ^ xlc[i] ^ xu[i]) != yu[i]):
            flag = False
            break
    return flag

def verify_lbox_layer(x, y, a, b, c):
    flag = True
    for i in range(0, 4):
        if not verify_lbox_single(x[i], y[i], a, b, c):
            flag = False
            break
    return flag

def verify_lbox_layer_mfold(x, y, a, b, c, m):
    flag = True
    for i in range(0, m):
        if not verify_lbox_layer(x[i], y[i], a, b, c):
            flag = False
            break
    return flag

def verify_xor(x, y, z):
    flag = True
    for i in range(0, len(x)):
        if (z[i] != (x[i] ^ y[i])):
            flag = False
            break
    return flag

def verify_xor_layer(x, y, z):
    flag = True
    for i in range(0, len(x)):
        if not verify_xor(x[i], y[i], z[i]):
            flag = False
            break
    return flag

def verify_xor_layer_mfold(x, y, z, m):
    flag = True
    for i in range(0, m):
        if not verify_xor_layer(x[i], y[i], z[i]):
            flag = False
            break
    return flag

def get_dict(res):
    tmp = res.split(" );\n")
    tmp = tmp[ : -1]
    value_dict = dict()
    for t in tmp:
        t = t.replace("ASSERT( ", "")
        x0, x1 = t.split(" = 0b")
        value_dict[x0] = int(x1)
    return value_dict

def get_value(var, value_dict):
    x = [[[0 for k in range(0, len(var[0][0]))] for j in range(0, len(var[0]))] for i in range(0, len(var))]
    for i in range(0, len(var)):
        for j in range(0, len(var[0])):
            for k in range(0, len(var[0][0])):
                x[i][j][k] = value_dict[var[i][j][k]]
    return x

def verify_solution(res, r_begin, r_end, m):
    value_dict = get_dict(res)

    sp = [[11, 8, 14], [10, 9, 11], [9, 4, 14], [8, 9, 7]]

    x = get_value(var_declare_mfold("x", r_begin, m, 4), value_dict)
    for r in range(r_begin, r_end):
        k = get_value(var_declare_mfold("k", r, m, 4), value_dict)
        y = get_value(var_declare_mfold("y", r, m, 4), value_dict)
        flag = verify_xor_layer_mfold(x, k, y, m)
        assert(flag)

        ty = get_value(var_declare_mfold("ty", r, m, 4), value_dict)
        tz = get_value(var_declare_mfold("tz", r, m, 4), value_dict)
        flag = verify_sbox_layer_mfold(ty, tz, m)
        assert(flag)

        x1 = get_value(var_declare_mfold("x", r + 1, m, 4), value_dict)
        z = get_value(var_declare_mfold("z", r, m, 4), value_dict)
        flag = verify_lbox_layer_mfold(z, x1, sp[r % 4][0], sp[r % 4][1], sp[r % 4][2], m)
        assert(flag)
        x = copy.deepcopy(x1)
    k = get_value(var_declare_mfold("k", r_end, m, 4), value_dict)
    y = get_value(var_declare_mfold("y", r_end, m, 4), value_dict)
    flag = verify_xor_layer_mfold(x, k, y, m)
    assert(flag)

    print("verify suceess")

################################################################

def call_solver(thread_num, solve_file, r_begin, r_end, m):
    stp_parameters = ["stp", "--CVC", "--cryptominisat", "--thread", str(thread_num), solve_file]
    res = subprocess.check_output(stp_parameters)
    res = res.replace("\r", "")[0:-1]
    print(res)
    if (res != "Valid."):
        verify_solution(res, r_begin, r_end, m)
    return True if res == "Valid." else False
