#!/bin/bash
echo "Q1 - PROFILING DES 3 ALGORITHMES FFT"
echo "===================================="
echo ""

for prog in fft_iterative fft_precompute fft_recursive; do
    f="../m5out_${prog}/stats.txt"
    if [ ! -f "$f" ]; then
        f="../SAUVEGARDE/m5out_${prog}/stats.txt"
    fi
    
    if [ -f "$f" ]; then
        echo "$prog:"
        echo "-----------"
        grep "committedInstType.*IntAlu " "$f" | head -1 | awk '{printf "  IntAlu: %s\n", $3}'
        grep "committedInstType.*FloatAdd[^A]" "$f" | head -1 | awk '{printf "  FloatAdd: %s\n", $3}'
        grep "committedInstType.*FloatMult[^A]" "$f" | head -1 | awk '{printf "  FloatMult: %s\n", $3}'
        grep "committedInstType.*FloatMultAcc" "$f" | head -1 | awk '{printf "  FloatMultAcc: %s\n", $3}'
        grep "committedInstType.*MemRead" "$f" | head -1 | awk '{printf "  MemRead: %s\n", $3}'
        grep "committedInstType.*MemWrite" "$f" | head -1 | awk '{printf "  MemWrite: %s\n", $3}'
        echo ""
    fi
done
