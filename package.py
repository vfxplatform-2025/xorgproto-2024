# -*- coding: utf-8 -*-
name = "xorgproto"
version = "2024.1"
authors = ["X.Org Foundation"]
description = "X Window System unified protocol definitions (replaces xproto)"

build_requires = [
    "gcc-11.5.0",
    "meson-1.3.0",
]

build_command = "python {root}/rezbuild.py install"

def commands():
    env.PATH.prepend("{root}/bin")
    env.PKG_CONFIG_PATH.prepend("{root}/share/pkgconfig")
    env.C_INCLUDE_PATH.prepend("{root}/include")
    env.CPLUS_INCLUDE_PATH.prepend("{root}/include")
