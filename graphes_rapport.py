import matplotlib.pyplot as plt

a7_kb  = [1, 2, 4, 8, 16]
a7_ipc = {'iter':[2.434,2.473,2.493,2.502,2.509],
           'pre' :[1.352,1.370,1.377,1.368,1.383],
           'rec' :[0.744,1.234,1.646,1.729,1.739]}
a7_cyc = {'iter':[10.20,10.04,9.96,9.92,9.90],
           'pre' :[8.43,8.32,8.27,8.33,8.24],
           'rec' :[60.62,36.56,27.41,26.10,25.94]}
a15_kb  = [2, 4, 8, 16, 32]
a15_ipc = {'iter':[2.428,2.605,2.703,2.746,2.771],
            'pre' :[1.367,1.388,1.394,1.402,1.407],
            'rec' :[1.161,1.547,1.617,1.645,1.653]}
a15_cyc = {'iter':[10.22,9.53,9.18,9.04,8.96],
            'pre' :[8.34,8.21,8.17,8.13,8.10],
            'rec' :[38.85,29.17,27.91,27.42,27.30]}
a7_l1  = [0.001948,0.004059,0.007958,0.015449,0.027947]
a15_l1 = [0.004305,0.008393,0.014889,0.028780,0.055675]
l2_a7, l2_a15 = 0.796282, 0.812390
core_a7, core_a15 = 0.394106, 1.888650
P_a7, P_a15 = 100, 500
clrs = {'iter':'#2196F3','pre':'#FF5722','rec':'#4CAF50'}
labs = {'iter':'iterative','pre':'precompute','rec':'recursive'}
mkrs = {'iter':'o','pre':'s','rec':'^'}

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
for k in ['iter','pre','rec']:
    kw = dict(color=clrs[k], marker=mkrs[k], lw=2, label=labs[k])
    axes[0,0].plot(a7_kb,  a7_ipc[k],  **kw)
    axes[0,1].plot(a15_kb, a15_ipc[k], **kw)
    axes[1,0].plot(a7_kb,  a7_cyc[k],  **kw)
    axes[1,1].plot(a15_kb, a15_cyc[k], **kw)
for ax, t, xl in zip(axes.flat,
    ['IPC - A7 (1GHz)','IPC - A15 (2.5GHz)',
     'Cycles (x1e6) - A7','Cycles (x1e6) - A15'],
    [a7_kb,a15_kb,a7_kb,a15_kb]):
    ax.set_title(t, fontweight='bold')
    ax.set_xlabel('L1 (kB)'); ax.legend(); ax.grid(alpha=0.3); ax.set_xticks(xl)
plt.tight_layout()
plt.savefig('/workspace/TP2/TP4/q4_q5.png', dpi=150, bbox_inches='tight')
print("q4_q5.png OK")

fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.plot(a7_kb, [2*x for x in a7_l1], 'o-', lw=2, label='L1 (I+D)')
ax1.plot(a7_kb, [2*x+l2_a7 for x in a7_l1], 's-', lw=2, label='L1+L2')
ax1.axhline(l2_a7, ls='--', color='gray', alpha=0.5, label='L2 seul')
ax1.set_title('Surface caches - A7', fontweight='bold')
ax1.set_xlabel('L1 (kB)'); ax1.set_ylabel('mm2')
ax1.legend(); ax1.grid(alpha=0.3); ax1.set_xticks(a7_kb)
ax2.plot(a15_kb, [2*x for x in a15_l1], 'o-', lw=2, label='L1 (I+D)')
ax2.plot(a15_kb, [2*x+l2_a15 for x in a15_l1], 's-', lw=2, label='L1+L2')
ax2.axhline(l2_a15, ls='--', color='gray', alpha=0.5, label='L2 seul')
ax2.set_title('Surface caches - A15', fontweight='bold')
ax2.set_xlabel('L1 (kB)'); ax2.set_ylabel('mm2')
ax2.legend(); ax2.grid(alpha=0.3); ax2.set_xticks(a15_kb)
plt.tight_layout()
plt.savefig('/workspace/TP2/TP4/tp4_q8_surface.png', dpi=150, bbox_inches='tight')
print("tp4_q8_surface.png OK")

a7_s  = [core_a7  + 2*x + l2_a7  for x in a7_l1]
a15_s = [core_a15 + 2*x + l2_a15 for x in a15_l1]
fig3, axes3 = plt.subplots(2, 2, figsize=(13, 9))
for k in ['iter','pre','rec']:
    kw = dict(color=clrs[k], marker=mkrs[k], lw=2, label=labs[k])
    axes3[0,0].plot(a7_kb,  [i/s for i,s in zip(a7_ipc[k],  a7_s)],  **kw)
    axes3[0,1].plot(a15_kb, [i/s for i,s in zip(a15_ipc[k], a15_s)], **kw)
    axes3[1,0].plot(a7_kb,  [i/P_a7  for i in a7_ipc[k]],  **kw)
    axes3[1,1].plot(a15_kb, [i/P_a15 for i in a15_ipc[k]], **kw)
for ax, t, xl in zip(axes3.flat,
    ['Eff. surf. A7 (IPC/mm2)','Eff. surf. A15 (IPC/mm2)',
     'Eff. ener. A7 (IPC/mW)', 'Eff. ener. A15 (IPC/mW)'],
    [a7_kb,a15_kb,a7_kb,a15_kb]):
    ax.set_title(t, fontweight='bold')
    ax.set_xlabel('L1 (kB)'); ax.legend(); ax.grid(alpha=0.3); ax.set_xticks(xl)
plt.tight_layout()
plt.savefig('/workspace/TP2/TP4/tp4_q9q11_efficacite.png', dpi=150, bbox_inches='tight')
print("tp4_q9q11_efficacite.png OK")
