#!/bin/env python

"""Rearrange FCI Rayleigh table files into the GeoIPS line format.

This module reads FCI MTG-I Rayleigh data for configured channels and writes
one data row per line to corresponding ``*_GeoIPS.dat`` files.
"""

# # # This source code is subject to the license referenced at
# # # https://github.com/NRLMMD-GEOIPS.

for fname in ["ch01", "ch02", "ch03", "ch04"]:

    fp = open("FCI_MTG1_rayleigh_" + fname + "_v1.dat", "r")
    outf = open("FCI_MTG1_rayleigh_" + fname + "_GeoIPS.dat", "w")

    newline = []

    for line in fp:
        newline += line.split()
        if len(newline) == 3:
            newline = []
        elif len(newline) == 19:
            outf.write(" ".join(newline) + "\n")
            newline = []
        elif len(newline) == 37:
            outf.write(" ".join(newline) + "\n")
            newline = []
