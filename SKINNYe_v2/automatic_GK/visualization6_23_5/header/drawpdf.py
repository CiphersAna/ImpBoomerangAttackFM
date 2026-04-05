#!/usr/bin/python
# -*- coding: UTF-8 -*-

import os
import copy
import subprocess

def draw_header():
    statement = "\\documentclass{standalone}\n\\usepackage{tikz}\n\\usetikzlibrary{patterns}\n\\begin{document}\n\\begin{tikzpicture}[scale=0.4]\n"
    return statement

def draw_trailer():
    statement = "\\end{tikzpicture}\n\\end{document}"
    return statement

def draw_rectangle(pos0, pos1, color):
    statement = ""
    statement += "\\draw[fill={}] ({}, {}) rectangle ({}, {})".format(color, pos0[0], pos0[1], pos1[0], pos1[1]) + ";\n"
    return statement

def draw_state(xshift, yshift, bv, bcolor, name, op):
    statement = "\\begin{scope}[xshift=" + "{}cm,yshift={}cm]\n".format(xshift, yshift)
    for i in range(0, 4):
        for j in range(0, 4):
            pos0 = [j, 3 - i]
            pos1 = [pos0[0] + 1, pos0[1] + 1]
            statement += draw_rectangle(pos0, pos1, bcolor[bv[i][j]])
    statement += "\\draw (2,4.7) node{\\textsf{" + name + "}};\n"
    if len(op) != 0:
        statement += "\\draw (5, 2) node{\\textsf{" + op + "}};\n"
    statement += "\\end{scope}\n"
    return statement

def run(statement, name):
    dir0 = "draw_result"
    if not os.path.exists(dir0):
        os.makedirs(dir0)
    f = open("draw_result/{}.tex".format(name), "w")
    f.write(statement)
    f.close()
    parameters = ["pdflatex", "draw_result/{}.tex".format(name)]
    subprocess.check_output(parameters)
    os.remove("{}.aux".format(name))
    os.remove("{}.log".format(name))
    os.rename("{}.pdf".format(name), "{}/{}.pdf".format(dir0, name))

if __name__ == "__main__":
    statement = ""
    statement += draw_header()
    bv = [[0 for jj in range(0, 4)] for ii in range(0, 4)]
    bv[0][0] = 1
    bv[0][1] = 2
    bv[3][3] = 2
    bcolor = ["white", "red", "gray"]

    statement += draw_state(0, 0, bv, bcolor, "$X_{3}$", "$SC$")
    statement += draw_trailer()
    run(statement, "test")
