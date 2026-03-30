import math
from sys import flags

listThetal: dict[str, float] = {}
listThetal["thetal0"] = 0.0
listThetal["thetal1"] = 0.0
listThetal["thetal2"]  = 0.0
listThetal["thetal3"]  = 0.0


dataBase: list[ListItem] = []

listCostFunctionDerivative: dict[str, float] = {}
listCostFunctionDerivative["E0"] = 0.0
listCostFunctionDerivative["E1"] = 0.0
listCostFunctionDerivative["E2"]  = 0.0
listCostFunctionDerivative["E3"]  = 0.0




class ListItem:
    TV: float 
    Radio: float
    Newspaper: float
    Sales: float 

    def __init__(self, TV: float ,Radio: float, Newspaper: float, Sales: float ):
        self.TV = TV
        self.Radio = Radio
        self.Newspaper = Newspaper
        self.Sales = Sales

    def __str__(self):
        return(f"TV : {self.TV}      Radio : {self.Radio}        Newspaper : {self.Newspaper}         Sales : {self.Sales}")


def readFile(nameFile:str) -> list[ListItem]:
    dataFile: list[ListItem] = []
    with open(nameFile, "r") as f:

        f.readline()

        for x in f.readlines():
            listItem:list[str]  = x.split(",")

            dataFile.append( ListItem( float(listItem[1]), float(listItem[2]),  float(listItem[3]), float(listItem[4])))

    return dataFile



def costFunction() -> float:
    costFunctionValue: float = 0.0
    for item in dataBase:
        hx: float = listThetal.get("thetal0") + item.TV * listThetal.get("thetal1") + item.Radio * listThetal.get("thetal2") + item.Newspaper * listThetal.get("thetal3")
        y: float = item.Sales
        costFunctionValue += math.pow(hx - y, 2)


    return costFunctionValue * float(1 / (2*len(dataBase)))

def derivativeOfCostFunctionXj(
        j: int) -> float:
    costFunctionValue: float = 0.0
    if j == 0:
        for item in dataBase:
                hx: float = listThetal.get("thetal0") + item.TV * listThetal.get("thetal1") + item.Radio * listThetal.get("thetal2") + item.Newspaper * listThetal.get("thetal3")
                y: float = item.Sales
                costFunctionValue += hx - y

        return costFunctionValue * float(1 / (len(dataBase)))

    else:
        for item in dataBase:
                hx: float = listThetal.get("thetal0") + item.TV * listThetal.get("thetal1") + item.Radio * listThetal.get("thetal2") + item.Newspaper * listThetal.get("thetal3")
                y: float = item.Sales

                xj: float
                if j == 1:
                    xj = item.TV
                elif j == 2:
                    xj = item.Radio
                else:
                    xj = item.Newspaper

                costFunctionValue += (hx - y) * xj

        return costFunctionValue * float(1 / len(dataBase))


if "__main__" == __name__:
    dataBase = readFile("Advertising.csv")

    listThetal["thetal0"] = float(input("Your thetal0 value : "))   #Bias
    listThetal["thetal1"] = float(input(f"Your thetal1 value : "))       #TV
    listThetal["thetal2"] = float(input(f"Your thetal2 value : "))         #Radio
    listThetal["thetal3"] = float(input(f"Your thetal3 value : "))         #Newspaper


    alpha: float = float(input(f"Your alpha value : "))
    # interation = input(f"Your interation value : ")

    E:float = costFunction()

    print(f"The lost function is : {E}")


    for x in range(0, 4):
        listCostFunctionDerivative.update({"E" + str(x): derivativeOfCostFunctionXj(j = x)})

    for x, y in listCostFunctionDerivative.items():
        print(f"The derivative of LostFunction {x} : {y}")

    for x in range(0, 4):
        listThetal.update({"thetal" + str(x): listThetal.get("thetal" + str(x)) - alpha*listCostFunctionDerivative.get("E" + str(x))})

    for x, y in listThetal.items():
        print(f"The new {x} value : {y}")




