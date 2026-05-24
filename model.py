import gurobipy as gp
from gurobipy import GRB

# Dữ liệu mẫu
crops = ['CaPhe','Bap','HoTieu']
T_list = [1,2]

p = {'CaPhe':3000, 'Bap':1200, 'HoTieu':3500}
c = {1:0.5, 2:0.5} # chi phí nước triệu/m3
w = {('CaPhe',1):4000, ('CaPhe',2):3000,
     ('Bap',1):1500, ('Bap',2):1200,
     ('HoTieu',1):3500, ('HoTieu',2):2800}
L = {
 ('CaPhe',1):5, ('CaPhe',2):5,
 ('Bap',1):2,   ('Bap',2):2,
 ('HoTieu',1):2,('HoTieu',2):2
}

U = {('CaPhe',1):50, ('CaPhe',2):50,
 ('Bap',1):20,   ('Bap',2):20,
 ('HoTieu',1):30,('HoTieu',2):30}
W = {1:50000,2:40000}
A = {1:70,2:60}
pipes = ['P1','P2']
C = {
  ('P1',1):30000, ('P1',2):30000, 
  ('P2',1):20000, ('P2',2):20000
}
a = {('CaPhe','P1'):0.5,('Bap','P1'):0.5,('HoTieu','P1'):0.5,
     ('CaPhe','P2'):0.5,('Bap','P2'):0.5,('HoTieu','P2'):0.5}
Delta = {
  ('CaPhe',2):10,('Bap',2):5,
  ('HoTieu',2):5} # max thay đổi diện tích

# Tạo model
m = gp.Model("MultiPeriodWaterAllocation")

# Biến x[i,t]
x = {}
for i in crops:
    for t in T_list:
        x[(i,t)] = m.addVar(lb=L[(i,t)], ub=U[(i,t)] if (i,t) in U else 1000, name=f"x_{i}_t{t}")

# Objective
m.setObjective(
    gp.quicksum(p[i]*x[(i,t)] - c[t]*w[(i,t)]*x[(i,t)] for i in crops for t in T_list),
    GRB.MAXIMIZE
)

# Ràng buộc nước
for t in T_list:
    m.addConstr(gp.quicksum(w[(i,t)]*x[(i,t)] for i in crops) <= W[t], name=f"Water_{t}")

# Ràng buộc tổng diện tích
for t in T_list:
    m.addConstr(gp.quicksum(x[(i,t)] for i in crops) <= A[t], name=f"Area_{t}")

# Ràng buộc năng lực ống
for k in pipes:
    for t in T_list:
        m.addConstr(gp.quicksum(a[(i,k)]*w[(i,t)]*x[(i,t)] for i in crops) <= C[(k,t)],
                    name=f"Pipe_{k}_t{t}")

# Ràng buộc thay đổi diện tích
for i in crops:
    for t in T_list[1:]:
        m.addConstr(x[(i,t)] - x[(i,t-1)] <= Delta[(i,t)], name=f"DeltaPos_{i}_t{t}")
        m.addConstr(x[(i,t-1)] - x[(i,t)] <= Delta[(i,t)], name=f"DeltaNeg_{i}_t{t}")

# Giải
m.optimize()

# In kết quả
print("Model status:", m.status) # 2 => Có nghiệm tối ưu

if m.status == GRB.OPTIMAL:
    for i in crops:
        for t in T_list:
            print(f"x_{i}_t{t} =", x[(i,t)].X)
else:
    print("Model không có nghiệm tối ưu.")
