class OperasBas:
    num1=0
    um2=0
    res=0

    def __int__(self,x,y):
        self.num1=x
        self.um2=y


    def suma(self):
        self.res=self.num1+self.um2
        print("La suma es: {}".format(self.res))

    def resta(self):
        self.res=self.num1-self.um2
        print("La resta es: {}".format(self.res))

def main():
    obj=OperasBas(4,6)
    obj.suma()

if __name__ == "__main__":
    main()