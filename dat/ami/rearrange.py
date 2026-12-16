#!/bin/env python

"""Rearrange AMI Rayleigh table files into the GeoIPS line format.

This module reads AMI Geo-Kompsat-2A Rayleigh data for configured channels and
writes one data row per line to corresponding ``*_GeoIPS.dat`` files.
"""

# # # This source code is subject to the license referenced at
# # # https://github.com/NRLMMD-GEOIPS.

for fname in ["ch01", "ch02", "ch03", "ch04"]:

    fp = open("AMI_GEOKOMPSAT-2A_rayleigh_" + fname + ".dat", "r")
    outf = open("AMI_GEOKOMPSAT-2A_rayleigh_" + fname + "_GeoIPS.dat", "w")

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
