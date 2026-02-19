import subprocess

def run_cacti(size_bytes, blocksize, tech_um):
    cfg = "-size (bytes) {}\n".format(size_bytes)
    cfg += "-block size (bytes) {}\n".format(blocksize)
    cfg += "-associativity 2\n"
    cfg += "-read-write port 1\n"
    cfg += "-exclusive read port 0\n"
    cfg += "-exclusive write port 0\n"
    cfg += "-single ended read ports 0\n"
    cfg += "-UCA bank count 1\n"
    cfg += "-technology (u) {}\n".format(tech_um)
    cfg += "-Array Power Gating - \"false\"\n"
    cfg += "-WL Power Gating - \"false\"\n"
    cfg += "-CL Power Gating - \"false\"\n"
    cfg += "-Bitline floating - \"false\"\n"
    cfg += "-Interconnect Power Gating - \"false\"\n"
    cfg += "-Power Gating Performance Loss 0.01\n"
    cfg += "-page size (bits) 8192\n"
    cfg += "-burst length 1\n"
    cfg += "-internal prefetch width 1\n"
    cfg += "-Data array cell type - \"itrs-hp\"\n"
    cfg += "-Data array peripheral type - \"itrs-hp\"\n"
    cfg += "-Tag array cell type - \"itrs-hp\"\n"
    cfg += "-Tag array peripheral type - \"itrs-hp\"\n"
    cfg += "-output/input bus width {}\n".format(blocksize)
    cfg += "-operating temperature (K) 360\n"
    cfg += "-cache type \"cache\"\n"
    cfg += "-tag size (b) \"default\"\n"
    cfg += "-access mode (normal, sequential, fast) - \"normal\"\n"
    cfg += "-design objective (weight delay, dynamic power, leakage power, cycle time, area) 0:0:0:0:100\n"
    cfg += "-deviate (delay, dynamic power, leakage power, cycle time, area) 60:100000:100000:100000:1000000\n"
    cfg += "-Optimize ED or ED^2 (ED, ED^2, NONE): \"NONE\"\n"
    cfg += "-Cache model (NUCA, UCA)  - \"UCA\"\n"
    cfg += "-NUCA bank count 0\n"
    cfg += "-Wire signaling (fullswing, lowswing, default) - \"Global_30\"\n"
    cfg += "-Wire inside mat - \"semi-global\"\n"
    cfg += "-Wire outside mat - \"semi-global\"\n"
    cfg += "-Interconnect projection - \"conservative\"\n"
    cfg += "-Core count 8\n"
    cfg += "-Cache level (L2/L3) - \"L3\"\n"
    cfg += "-Add ECC - \"true\"\n"
    cfg += "-Print level (DETAILED, CONCISE) - \"DETAILED\"\n"
    cfg += "-Print input parameters - \"true\"\n"
    cfg += "-Force cache config - \"false\"\n"

    cfgfile = "/tmp/cacti_tmp_{}_{}_{}.cfg".format(size_bytes, blocksize, tech_um)
    with open(cfgfile, 'w') as f:
        f.write(cfg)

    result = subprocess.run(
        ["/workspace/TP2/TP4/cacti_new/cacti", "-infile", cfgfile],
        capture_output=True, text=True,
        cwd="/workspace/TP2/TP4/cacti_new"
    )
    output = result.stdout + result.stderr

    area, access = None, None
    for line in output.split('\n'):
        if 'Data array: Area (mm2):' in line:
            try: area = float(line.split(':')[-1].strip())
            except: pass
        if 'Access time (ns):' in line:
            try: access = float(line.split(':')[-1].strip())
            except: pass
    return area, access

print("=== A7: bloc 32B, 32nm (L1 instruction + donnees) ===")
print("{:<8} {:<15} {:<15}".format("Size", "Area_1bank(mm2)", "AccessTime(ns)"))
a7_areas = {}
for kb in [1, 2, 4, 8, 16]:
    area, acc = run_cacti(kb*1024, 32, 0.032)
    a7_areas[kb] = area
    if area:
        print("{:<8} {:<15.6f} {:<15.4f}".format("{}kB".format(kb), area, acc))
    else:
        print("{:<8} FAILED".format("{}kB".format(kb)))

print("\n=== A15: bloc 64B, 32nm (L1 instruction + donnees) ===")
print("{:<8} {:<15} {:<15}".format("Size", "Area_1bank(mm2)", "AccessTime(ns)"))
a15_areas = {}
for kb in [2, 4, 8, 16, 32]:
    area, acc = run_cacti(kb*1024, 64, 0.032)
    a15_areas[kb] = area
    if area:
        print("{:<8} {:<15.6f} {:<15.4f}".format("{}kB".format(kb), area, acc))
    else:
        print("{:<8} FAILED".format("{}kB".format(kb)))

print("\n=== L2: 512kB, 32nm ===")
area_l2_a7,  acc = run_cacti(512*1024, 32, 0.032)
area_l2_a15, acc = run_cacti(512*1024, 64, 0.032)
print("L2 A7  (bloc 32B): {} mm2".format(area_l2_a7))
print("L2 A15 (bloc 64B): {} mm2".format(area_l2_a15))

print("\n=== SURFACES TOTALES (L1I + L1D + L2) ===")
print("Note: surface totale = 2*L1_area (I+D separees) + L2_area")
print("\nA7:")
for kb in [1, 2, 4, 8, 16]:
    if a7_areas.get(kb):
        total_l1 = 2 * a7_areas[kb]
        total = total_l1 + (area_l2_a7 or 0)
        print("  {}kB: L1_total={:.6f} mm2  L2={:.6f} mm2  Total={:.6f} mm2".format(
            kb, total_l1, area_l2_a7 or 0, total))

print("\nA15:")
for kb in [2, 4, 8, 16, 32]:
    if a15_areas.get(kb):
        total_l1 = 2 * a15_areas[kb]
        total = total_l1 + (area_l2_a15 or 0)
        print("  {}kB: L1_total={:.6f} mm2  L2={:.6f} mm2  Total={:.6f} mm2".format(
            kb, total_l1, area_l2_a15 or 0, total))
