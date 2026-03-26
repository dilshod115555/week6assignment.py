def track_change(func):
    def wrapper(*args,  **kwargs):
     result =  function(*args , **kwargs)
     print(f"[STOCK] {result}")
     return result 
    return wrapper 
class Ingredient:
    def __init__(self, name, cost_per_unit, units): 
      _all_ingredients = []
      self.name = name
      self.cost_per_unit =(cost_per_unit)
      self.units =int(units)      
      Ingredient._all_ingredients.append(self)
    @track_change
    def order(self, amount):
      self.units += amount
      return f"{self.name}: ordered {amount}, now {self.units}"
    @track_change
    def use(self, amount):
        if amount > self.units:
          return "Not enough " + self.name + " in kitchen"
        else:
            self.units -= amount
            return f"{self.name}: used {amount}, now {self.units}"
    def total_cost(self):
        value = self.cost_per_unit * self.units
        return float(round(value, 1))
    @classmethod
    def from_order_form(cls, entry):
        parts = entry.split(":")
        name = parts[0]
        cost = float(parts[1])
        units = int(parts[2])
        return Ingredient(name, cost, units)
    @staticmethod
    def is_valid_code(code):
        if code[:4] != "ING-":
            return False
        if code[4:].isdigit():
            return True
        return False
    @classmethod
    def kitchen_value(cls):
        total = 0
        for item in cls._all_ingredients:
            total += item.total_cost()
        return float(round(total, 1))
i1 = Ingredient("Rice", 3.20, 60)