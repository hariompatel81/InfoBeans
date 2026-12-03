import pickle

p = {
  "id" : 101,
  "name" : "Hariom",
  "age" : 22
}

# ----> load()
# ----> dump()

try:
  with open("company.pkl","r+b") as f:
    data = pickle.loads(f)
    print(data)
    print("Opration Success......")
except OSError as e:
  print(e)
