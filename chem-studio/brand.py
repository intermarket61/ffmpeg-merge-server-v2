"""Brand tokens for the chemistry channel. Every scene imports from here.
Change a value here and every video changes with it."""

# --- Colour code (same job as the model channel: colour means something) ---
BLACK   = "#000000"   # the field
WHITE   = "#FFFFFF"   # captions, labels, bonds
MUTED   = "#8E97AB"   # axes, grids, skipped steps
CYAN    = "#19E3FF"   # electrons, charge, bonds forming
AMBER   = "#FFB52E"   # heat, energy, enthalpy
GREEN   = "#3DF2A0"   # reactions, catalysts, the chemistry signature
RED     = "#FF4A3D"   # danger only, and the thumbnail underline

# Chapter tints: 5% shifts of the black field, barely visible, felt not seen.
TINT_COLD = "#05070D"   # atomic-scale chapters
TINT_WARM = "#0D0605"   # heat and energy chapters

# --- CPK element colours, used for every atom in every video ---
CPK = {
    "H": "#F4F4F4", "C": "#6B7280", "N": "#3B6CFF", "O": "#FF3B2E",
    "S": "#FFD23F", "Cl": "#3DF2A0", "Na": "#B06CFF", "K": "#B06CFF",
    "P": "#FF9A3D", "F": "#9DFFC9", "Br": "#A5392B", "I": "#7A3FA0",
}
# Relative sphere radii for ball-and-stick (not to scale, just consistent)
RADIUS = {"H": 0.22, "C": 0.34, "N": 0.33, "O": 0.32, "S": 0.40,
          "Cl": 0.42, "Na": 0.45, "K": 0.50, "P": 0.40, "F": 0.30,
          "Br": 0.44, "I": 0.48}

# --- Type ---
FONT = "Manrope"        # install it; Pango falls back to the default sans if missing
SIZE_TITLE   = 56       # chapter cards
SIZE_CAPTION = 30       # spoken captions
SIZE_LABEL   = 18       # diagram labels

# --- Motion ---
T_IN      = 0.6         # entrances and exits
T_DRAW    = 1.6         # draw-on paths
T_HOLD    = 0.5         # beat pause after a deduction
GLOW_OPACITY = 0.30     # every glow is its accent at 30%
