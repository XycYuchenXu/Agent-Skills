#!/usr/bin/env python3
"""Compatibility entry point for the shared schematic generator."""
if __package__:
    from .generate_schematic_ai import ScientificSchematicGenerator, main
else:
    from generate_schematic_ai import ScientificSchematicGenerator, main


if __name__ == "__main__":
    main()
