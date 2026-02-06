# xorgproto 2024.1 (Major v2024)

VFX Platform 2025 compatible build package for xorgproto.

## Package Information

- **Package Name**: xorgproto
- **Version**: 2024.1
- **Major Version**: 2024
- **Repository**: vfxplatform-2025/xorgproto-2024
- **Description**: X Window System unified protocol definitions (replaces xproto)

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
xorgproto/
├── 2024.1/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/xorgproto/2024.1`

## Version Strategy

This repository contains **Major Version 2024** of xorgproto. Different major versions are maintained in separate repositories:

- Major v2024: `vfxplatform-2025/xorgproto-2024`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
