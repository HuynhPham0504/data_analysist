import gurobipy as gp

try:
    model = gp.Model('HelloWorld')
    model.optimize()
    print("------------------------")
    print("Đã cài được gurobi")
except:
    print("Chưa cài được gurobi, đọc kỹ lại hướng dẫn")