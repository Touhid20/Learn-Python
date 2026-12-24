class Korean:
    def speak(self):
        print("speak in korean")

class Bangladesh:
    def speak(self):
        print("speak in Bangladesh")

def trnslation(people):
    people.speak()

k = Korean()
b = Bangladesh()

trnslation(k)
trnslation(b)