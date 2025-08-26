class Student:
  def __init__(self,name,age):
    self.name=name
    self.age=age
  def info(self):
    return f"名字：{self.name} 年龄：{self.age}"

a=Student("zr",22)
a.info()
