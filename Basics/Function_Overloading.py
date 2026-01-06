class Greet:
    def greetings(self,name=None):
        if name:
            print("Hello ",name)
        else:
            print("Hello")
greet=Greet()
greet.greetings("Anna") #here it prints along with name ie : the if part
greet.greetings() #here it prints else part