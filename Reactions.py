# only doing aA -> bB rn

class Reaction:
    def __init__(self, reactant, rCoeff, product, pCoeff, rateConstant, reactantInitial, productInitial):
        self.reactant, self.rCoeff = reactant, rCoeff
        self.product, self.pCoeff = product, pCoeff
        self.rateConstant = rateConstant

        self.reactantInitial, self.productInitial = reactantInitial, productInitial
    
        print(f"\nReaction object created: {self.toString()}")

    def setRateConstant(self, rateConstant):
        self.rateConstant = rateConstant

    def setReactantConcentration(self, initialConcentration):
        self.reactantInitial = initialConcentration
        
    def setProductConcentration(self, initialConcentration):
        self.productInitial = initialConcentration

    def displayConcentrations(self):
        return f"Initial Concentrations: [{self.reactant}] = {self.reactantInitial} M, [{self.product}] = {self.productInitial} M."

    def toString(self):
        return f"\nReaction: {self.rCoeff} {self.reactant} -> {self.pCoeff} {self.product}\n" + self.displayConcentrations() + "\n"
