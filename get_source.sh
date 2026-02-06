#!/bin/bash
set -e

VERSION=2024.1
TAR_NAME=xorgproto-${VERSION}.tar.xz
URL=https://www.x.org/releases/individual/proto/${TAR_NAME}

mkdir -p source
cd source

if [ ! -f "$TAR_NAME" ]; then
    echo "Downloading xorgproto ${VERSION}"
    wget "$URL"
fi

if [ ! -d "xorgproto-${VERSION}" ]; then
    echo "Extracting..."
    tar -xf "$TAR_NAME"
fi

echo "xorgproto source ready at source/xorgproto-${VERSION}"
