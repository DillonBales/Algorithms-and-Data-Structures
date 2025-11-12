class Counter():
    count = 0
    
    def __init__(self):
        # self.set_count = set_count
        # Counter.count = self.set_count
        pass

    def plus1(self):
       Counter.count += 1
       return Counter.count
    
    def reset_count(self):
       Counter.count = 0
       return Counter.count
    
    def display_count(self):
       print(Counter.count)

    def input_count(self):
       inputed_count = input("What is the count: ")
       return inputed_count

    def return_count(self):
      return Counter.count
    
    def set_count(self, new_count):
       Counter.count = new_count
       return Counter.count 
    

    


