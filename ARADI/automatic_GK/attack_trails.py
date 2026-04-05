#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy
import attack_bs
import attack_ks

def lower_trails(k):
    rns = [10, 11, 12, 13, 14, 15, 16]
    lk = attack_ks.trailerks(k, rns)
    k10 = copy.deepcopy(lk[0][0 : 4])
    k11 = copy.deepcopy(lk[1][4 : 8])
    k12 = copy.deepcopy(lk[2][0 : 4])
    k13 = copy.deepcopy(lk[3][4 : 8])
    k14 = copy.deepcopy(lk[4][0 : 4])
    k15 = copy.deepcopy(lk[5][4 : 8])
    k16 = copy.deepcopy(lk[6][0 : 4])

    lstate = dict()
    x13 = [[0 for jj in range(0, 32)] for ii in range(0, 4)]
    y13 = attack_bs.xorud(x13, k13)
    z13 = attack_bs.sboxl(y13)
    lstate["x13"] = x13
    lstate["k13"] = k13
    lstate["y13"] = y13
    lstate["z13"] = z13

    lstate["k14"] = attack_bs.lboxd(k14, 10, 9, 11)
    x14 = attack_bs.xorud(z13, lstate["k14"])
    y14 = attack_bs.lboxud(x14, 10, 9, 11)
    z14 = attack_bs.sboxl(y14)
    lstate["x14"] = x14
    lstate["y14"] = y14
    lstate["z14"] = z14

    lstate["k15"] = attack_bs.lboxd(k15, 9, 4, 14)
    x15 = attack_bs.xorud(z14, lstate["k15"])
    y15 = attack_bs.lboxud(x15, 9, 4, 14)
    z15 = attack_bs.sboxl(y15)
    lstate["x15"] = x15
    lstate["y15"] = y15
    lstate["z15"] = z15

    lstate["k16"] = attack_bs.lboxd(k16, 8, 9, 7)
    x16 = attack_bs.xorud(z15, lstate["k16"])
    lstate["x16"] = x16

    return lstate

if __name__ == "__main__":

    def print_keys(k):
        for rk in k:
            print(rk)

    lk = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

    ls = lower_trails(lk)

    print_keys(ls["y14"])



