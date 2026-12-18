# Addendum: B's "can reach them" drops (no team channel; paid influencers instead). A's Gap uses the 05b revision (6->5).
import random
W={'F':.15,'I':.15,'P':.15,'G':.12,'U':.11,'S':.07,'X':.25}
K='FIPGUSX'
base=[
("A",8,6,6,5,8,8,8),
("B",7,7,8,4,7,7,9),
("C",6,7,5,3,4,4,9),
("D",7,9,5,8,6,7,5),
("α",8,8,7,4,9,7,3),
("β",9,9,5,3,8,6,2),
("δ",10,6,4,4,5,8,9),
]
def sc(r): return sum(W[k]*v for k,v in zip(K,r[1:8]))
def sens(D,N=10000,seed=7):
  random.seed(seed); t1={r[0]:0 for r in D}; t3={r[0]:0 for r in D}
  for _ in range(N):
    s=sorted(((r[0],sum(W[k]*max(1,min(10,v+random.choice([-1,0,1]))) for k,v in zip(K,r[1:8]))) for r in D),key=lambda x:-x[1])
    t1[s[0][0]]+=1
    for x in s[:3]: t3[x[0]]+=1
  return {k:(round(100*t1[k]/N),round(100*t3[k]/N)) for k in t1}
for label,reach in (("before (reach 8)",8),("reach 5",5),("reach 4",4)):
  fit=(9+reach+9)/3
  D=[r if r[0]!="B" else ("B",7,7,8,4,7,7,fit) for r in base]
  print(f"## {label}: B fit=(9+{reach}+9)/3={fit:.2f}")
  print("  ", ", ".join(f"{r[0]} {sc(r):.2f}" for r in sorted(D,key=lambda r:-sc(r))[:4]))
  s=sens(D); print("   #1/top3 %:", {k:s[k] for k in ("A","B","δ","D")})
