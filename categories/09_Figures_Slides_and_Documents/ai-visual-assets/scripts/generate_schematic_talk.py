#!/usr/bin/env python3
"""Compatibility entry point for the shared schematic generator."""
if __package__:
    from .generate_schematic import main
else:
    from generate_schematic import main


if __name__ == "__main__":
    main()
