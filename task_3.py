'''Q3. Create a Hybrid Inheritance program: (3 Marks)
• Father: property(), business()
• Son(Father): study()
• Daughter(Father): dance()
• GrandChild(Son, Daughter): gaming()
Create object of GrandChild and call ALL methods.'''

class Father:
    def property(self,name):
        self.name = name
        print(f"Father own property for {self.name}")

    def business(self):
        print("Father is doing Business")

class Son(Father):
    def Study(self):
        print(f"{self.name} is studying")

class Daughter(Father):
    def dance(self):
        print(f"{self.name}'s sister is dancing!")

class Grandchild(Son, Daughter):
    def gaming(self):
        print("He is always playing Games!")

g = Grandchild()
g.property("Prashant")
g.business()
g.Study()
g.dance()
g.gaming()