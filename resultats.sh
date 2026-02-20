#!/bin/bash
get() { grep "^system.cpu.$1 " "$2" 2>/dev/null | awk '{print $2}'; }

echo "Q4 - CORTEX A7"
echo "=============="
for prog in fft_iterative fft_precompute fft_recursive; do
    echo ""
    echo "$prog:"
    printf "%-6s %10s %12s\n" "L1" "IPC" "Cycles(M)"
    for l1 in 1kB 2kB 4kB 8kB 16kB; do
        f="m5out_${prog}_A7_${l1}/stats.txt"
        if [ -f "$f" ] && [ -s "$f" ]; then
            ipc=$(get ipc $f)
            cyc=$(get numCycles $f)
            printf "%-6s %10s %12.2f\n" "$l1" "$ipc" "$(awk -v c=$cyc 'BEGIN{print c/1e6}')"
        fi
    done
done

echo ""
echo "Q5 - CORTEX A15"
echo "==============="
for prog in fft_iterative fft_precompute fft_recursive; do
    echo ""
    echo "$prog:"
    printf "%-6s %10s %12s\n" "L1" "IPC" "Cycles(M)"
    for l1 in 2kB 4kB 8kB 16kB 32kB; do
        f="m5out_${prog}_A15_${l1}/stats.txt"
        if [ -f "$f" ] && [ -s "$f" ]; then
            ipc=$(get ipc $f)
            cyc=$(get numCycles $f)
            printf "%-6s %10s %12.2f\n" "$l1" "$ipc" "$(awk -v c=$cyc 'BEGIN{print c/1e6}')"
        fi
    done
done

# Export CSV
echo "Programme,CPU,L1_kB,IPC,Cycles" > data.csv
for prog in fft_iterative fft_precompute fft_recursive; do
    for l1 in 1kB 2kB 4kB 8kB 16kB; do
        f="m5out_${prog}_A7_${l1}/stats.txt"
        [ -f "$f" ] && [ -s "$f" ] && echo "$prog,A7,${l1%kB},$(get ipc $f),$(get numCycles $f)" >> data.csv
    done
    for l1 in 2kB 4kB 8kB 16kB 32kB; do
        f="m5out_${prog}_A15_${l1}/stats.txt"
        [ -f "$f" ] && [ -s "$f" ] && echo "$prog,A15,${l1%kB},$(get ipc $f),$(get numCycles $f)" >> data.csv
    done
done
echo "✓ CSV: data.csv"
