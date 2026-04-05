#!/usr/bin/python
# -*- coding: UTF-8 -*-

import copy

class attack_var:
    name = "" # such as x_0_0 
    state = 0 # 0 inactive  1 active  2 unknown
    related_var = []
    related_var_len = 0
    guess_key = []

    def __init__(self, name, state):
        self.name = name
        self.state = state
    def set_state(self, state):
        self.state = state
    def set_related_var(self, related_var, related_var_len):
        self.related_var = related_var
        related_var_len = related_var_len
    def set_guess_key(self, guess_key):
        self.guess_key = guess_key
