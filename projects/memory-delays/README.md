# memory-delays

Follow-up to the 2026-12-04 memory automaton. For delay `d`, each cell's next state is `rule(row) XOR row-from-d-rows-ago` (`d=0` is the plain rule). Compares density and zlib compressibility (structure compresses, noise doesn't) for bases rule 30 and rule 90, against random noise.

Run: `python3 delays.py` (standard library only). Real output is saved in `output.txt`.

## seeds.py (2026-12-07)
Checks whether delay-1 flooding depends on the single-cell start. Result in `seeds_output.txt`: random starts don't flood; the lone-cell start does (tail density 0.579 vs about 0.50).
