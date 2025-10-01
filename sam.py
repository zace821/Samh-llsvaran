import os
os.system("cls")
while True:
    print("""
    Fråga 1      
    Vilket kön hade dom första programerana?

    a)  Man
    b)  Kvinna        
    c)  Pokemon
    d)  ingen vet      
    """)
    
    gender = input("")
    if gender == "b":
        print("Rätt bra jobbat!!!")
        break
    else:
        print("Fel försök igen")

while True:
    print("""
    Fråga 2      
    Vilket material var hålkortet gjort av?

    a)  Papper
    b)  Metal        
    c)  Platinum
    d)  Diamant   
    e)  nitroglycerin        
    """)
    
    mat = input("")
    if mat == "a":
        print("Rätt bra jobbat!!!")
        break
    else:
        print("Fel försök igen")

while True:
    print("""
    Fråga 3      
    Vart jobbade Margaret Hamilton?

    a)  MicroHard
    b)  Samsung        
    c)  Nvida
    d)  Microsoft
    e)  NASA         
    """)
    
    company = input("")
    if company == "e":
        print("Rätt bra jobbat!!!")
        break
    else:
        print("Fel försök igen")

while True:
    print("""
    Fråga 4      
    När blev internet tillgängligt för almenheten?

    a)  1939
    b)  1975        
    c)  1990
    d)  2011      
    """)
    
    year = input("")
    if year == "c":
        print("Rätt bra jobbat!!!")
        break
    else:
        print("Fel försök igen")
print("""
Vad tyckte du om texten?
      
a) Den var bra
b) Den var dålig
c) Meh      
""")
opinion = input("") 
if opinion == "a": 
    print("vad bra att du gillade den!")    
elif opinion == "b":
    for _ in range(10):
        print("varför?!?!?!?")   
elif opinion == "c": 
    print("Men den är ju så bra")       