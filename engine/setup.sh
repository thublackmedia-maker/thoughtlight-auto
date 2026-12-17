#!/bin/sh
# One-time setup for a fresh session. Run from repo root.
python3 -c "import cairocffi, fluidsynth, scipy, numpy" 2>/dev/null || pip install --break-system-packages -q cairocffi pyfluidsynth scipy numpy
SF=/home/claude/sf/GeneralUser-GS/GeneralUser-GS.sf2
[ -f "$SF" ] || { mkdir -p /home/claude/sf && git clone --depth 1 https://github.com/mrbumpy409/GeneralUser-GS /home/claude/sf/GeneralUser-GS; }
fc-list | grep -qi anton || echo "WARN: Anton font missing"
fc-list | grep -qi poppins || echo "WARN: Poppins font missing"
echo SETUP_OK
