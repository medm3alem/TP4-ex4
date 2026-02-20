#!/bin/bash
GEM5="/root/gem5/build/RISCV/gem5.opt"
CFG="system_config/RISCV_se_cache.py"

echo "=== Simulations TP4 ==="
total=30
count=0

# Q4 - A7
for prog in fft_iterative fft_precompute fft_recursive; do
    for l1 in 1kB 2kB 4kB 8kB 16kB; do
        count=$((count+1))
        echo "[$count/$total] $prog A7 $l1"
        timeout 1800 $GEM5 --outdir=m5out_${prog}_A7_${l1} $CFG \
            -b build/${prog}.riscv --l1i-size=$l1 --l1d-size=$l1 \
            --l2-size=512kB --cpu-freq=1GHz --cache-line=32 \
            2>&1 | cat > /dev/null
    done
done

# Q5 - A15
for prog in fft_iterative fft_precompute fft_recursive; do
    for l1 in 2kB 4kB 8kB 16kB 32kB; do
        count=$((count+1))
        echo "[$count/$total] $prog A15 $l1"
        timeout 1800 $GEM5 --outdir=m5out_${prog}_A15_${l1} $CFG \
            -b build/${prog}.riscv --l1i-size=$l1 --l1d-size=$l1 \
            --l2-size=512kB --cpu-freq=2.5GHz --cache-line=64 \
            2>&1 | cat > /dev/null
    done
done

echo "✓ Terminé"
