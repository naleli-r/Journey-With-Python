# Naleli Ramashamole
# Problem solving
# 7 August 2022

import math

def main():
    physics = 38
    math = 19+41
    com_sci = (160-physics)-60
    
    print("a.")
    print("-", physics, "students major in Physics.")
    print("-",math, "students major in Mathematics.")
    print("-",com_sci, "students major in Computer Science.")
    
    print("")
    
    choc_chip_comsci = 33
    banana_comsci = 21
    choc_comsci = com_sci - (choc_chip_comsci + banana_comsci) # 62-(33+21) = 33
    choc = physics - choc_comsci #38-8 = 30
    print("-", choc, "students expressed a preference for chocolate.")
    
    choc_chip_maths = 41
    choc_chip_comsci = 33
    choc_phys = 22
    choc_chip_phys = 111 - choc_chip_maths - choc_chip_comsci - choc_comsci - choc_phys #111-41-33-8-22 = 7
    choc_chip = choc_chip_maths + choc_chip_comsci + choc_chip_phys #41+33+7 = 81
    print("-", choc_chip, "students expressed a preference for chocolate chip.")
    banana = 160 - choc - choc_chip
    print("-", banana, "students expressed a preference for chocolate.")
    
    print("")
    
    banana_maths = 60 - choc_chip_maths #60-41 = 19
    print("- Mathematics:", choc_chip_maths, "prefer chocolate chip,", banana_maths, "prefer banana and 0 prefer chocolate.")
    print("- Computer Science:", choc_chip_comsci, "prefer chocolate chip,", banana_comsci, "prefer banana and", choc_comsci, "prefer chocolate.")
    banana_phys = 49 - banana_comsci - banana_maths
    print("- Physics:", choc_chip_phys, "prefer chocolate chip,", banana_phys, "prefer bananas and", choc_phys, "prefer chocolate.")
    
    print("b.")
    print("- P(n) = 2n")
main()