import sys
sys.path.append('../')
from src.clgc.__base import *

syllogism = FOLSyllogism("LocatedOn(newYorkCity, eastCoast)\n LocatedOn(seattle, westCoast)\n ∀x ∀y ∀z ((TravelingFrom(x, y) ∧ LocatedOn(y, eastcoast) ∧ TravelingTo(x, z) ∧ LocatedOn(z, westcoast)) → OnLongFlight(x))\n")
#syllogism = FOLSyllogism("LargeComplex(shafaq-asiman) ∧ LargeComplex(shafaq-asiman) ∧ Offshore(shafaq-asiman) ∧ GeologicalStructures(shafaq-asiman) ∧ In(shafaq-asiman, caspiansea)\nNorthwestOf(baku, shafaq-asiman)\n ∀x ∀y (NorthwestOf(x, y) → SoutheastOf(y, x))\n")

# test for tfl+
tfl_plus_syllogism = FOLSyllogism.fol_to_tfl_plus(syllogism.syllogism)
print("*** TFL+ STRING:", tfl_plus_syllogism)
print("*** Output TFL+ json format ***")
json_tfl_plus = FOLSyllogism.treeify(tfl_plus_syllogism+'\n', grammar="tfl+", format="json")
print(json_tfl_plus)
print("*** Output simplified TFL+ AST ***")
#print(simplify_tree(json_tfl_plus))
print("*** Output TOON TFL+ ***")
print(FOLSyllogism.toonify(FOLSyllogism.simplify_tree(json_tfl_plus), grammar="tfl+"))
