numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]  # [1, 4, 9, 16, 25]

# 2. 字典操作
data = {'name': 'Alice', 'age': 30}
data.get('name')  # 'Alice'
data["name"]  # 'Alice'

def process_data(data):
    return data * 2

# 4. 异常处理
try:
    result = 10 / 0
except ZeroDivisionError:
    result = 0
print(result)

def main():
  print(process_data(10))
  print(result)

if __name__ == "__main__":
  main()
