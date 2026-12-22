#!/usr/bin/env python3
"""Rebuild every generated page and re-sync the identity schema.

Usage (from the repo root):   python3 tools/build_all.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_biography  # noqa: E402
import build_fashion_qa  # noqa: E402
import sync_entity  # noqa: E402

build_fashion_qa.main()
build_biography.build_page()
build_biography.build_llms()
sync_entity.main()
