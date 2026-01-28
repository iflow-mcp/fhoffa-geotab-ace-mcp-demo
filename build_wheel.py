#!/usr/bin/env python3
import build
import sys

try:
    build.build(src='.', distributions=['wheel'])
    print("Build successful!")
except Exception as e:
    print(f"Build failed: {e}")
    sys.exit(1)