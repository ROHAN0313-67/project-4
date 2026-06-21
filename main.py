class Robot:
   
    def __init__(self , name):
        self.name = "tom"

   
    def introduce(self):
        print(f"hello i'm {"self.name"}")

robot1 = Robot("Tom")
robot2 = Robot("Jerry")

robot1.introduce()
robot2.introduce()