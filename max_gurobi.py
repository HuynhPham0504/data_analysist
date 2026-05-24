import gurobipy as gb
from gurobipy import GRB

def Color(N):
  m = gb.Model("Bai toan Color(N,2)")

  x = m.addVars(range(1, N+1), vtype=GRB.BINARY, name="x")

  for a in range(1, N):
    for b in range(a+1, N+1):
      c = a+b
      if c <= N:
        m.addConstr(x[a] + x[b] + x[c] >= 1)
        m.addConstr(x[a] + x[b] + x[c] <= 2)

  m.setObjective(0, GRB.MAXIMIZE)
  m.optimize()

  return m.Status == GRB.OPTIMAL

N = 1
while Color(N):
  N += 1

print("Gia tri Max N la", N-1)