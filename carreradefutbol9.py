import random
while True:
    a = input("elige tu club!: ")
    tigre = "Tigre"
    river = "River"
    if(a==tigre):
        b = input("quieres ser titular o suplente?: ")
        Titular = "titular"
        Suplente = "suplente"
    if(b==Titular):
        print("Has sido rechazado y cedido!")
        d = input("elige Lanus o Huracan para ser cedido!: ")
        lanus = "Lanus"
        huracan = "Huracan"
        
        if(d==lanus):
            print("Mala suerte! Has fracasado en Lanus y tu carrera se ha arruinado!")
        else:
            print("has sido un exito en Huracan siendo titular y heroe en la libertadores! FELICIDADES!")
            break
    else:
        print("seras suplente en Tigre!")
        print("ya has jugado tus primeros partidos como suplente")
        e = input("estas a gusto?: ")
        f = "si"
    if(e==f):
        print("fracasaste en Tigre!")
    else:
        print("Convenciste al dt y seras titular!")
        print("Ahora estas en un partido y debes patear un penal!")
        lados = ["derecha","izquierda","centro"]
        jugador = input("elige donde patear!: ")
        arquero = random.choice(lados)
        print("El arquero fue hacia: " + arquero)
        if(arquero==jugador):
            print("ATAJO EL ARQUERO")
        else:
            print("QUE GOLAZOOO")
            print(" metiste un golazo y seras titular indiscutido!")
            print("...............................................")
            print("el Liverpool ha visto tu gran desempeño!")
            oferta = input("EL Liverpool quiere ficharte! Aceptas?: ")
            respuesta1 = "si"
            if(oferta==respuesta1):
                print("Has sido fichado por el Liverpool y seras titular!")
                print("Estas en un partido importante vs el city para quedar 4to en la premier!")
                print("........................................................................")
                jugada = input("QUEDASTE MANO A MANO VS DONARUMMA ELIGE QUE HACER PICARLA,PASE,RASO: ")
                import random

                atajada1 = (["salir del arco","quedarse en el arco"])
                donarumma = random.choice(atajada1)
                #si donarumma sale del arco:
                if(donarumma == "salir del arco" and jugada == "PICARLA"):
                    print("SALE DONARUMMAAAA LA PICAAAAAA GOLLLLLL")
                #donaruma pase
                elif(donarumma == "salir del arco" and jugada == "PASE"):
                    print("SALE DONARUMMAAAAA PELOTA PARA GAKPOOO!")
                    print("INTERCEPTA DONARUMMAA!")
                #donarumma raso
                elif(donarumma == "salir del arco" and jugada == "RASO"):
                    print("SALE DONARUMMAAAA LE PEGAAAA NOOO PUEDE SER, SE LA TIRO RASO Y DONARUMMA HIZO LO SUYO, TAPADON DEL ITALIANO")
                #donarumma se queda y la pica
                elif(donarumma == "quedarse en arco" and jugada == "PICARLA"):
                    print("CORRE SOLO; DONARUMMA SE QUEDA EN EL ARCO AHI VAAAAA!")
                    print("NOO PUEDE SER! SE LA INTENTO PICAR MIENTRAS DONARUMMA AUN SEGUIA EN EL ARCO!")
                #donaruma se queda y pase 
                elif(donarumma == "quedarse en el arco" and jugada == "PASE"):
                    print("PASE PARA GAKPOOOOOOO!")
                    print("SE QUEDA DONARUMMAAAAA GOLLLLLLLLLL DE GAKPO!")
                #donaruma se queda y raso
                elif(donarumma == "quedarse en el arco" and jugada == "RASO"):
                    print("DONARUMMA SE QUEDA EN EL ARCO AHI VA SOLOOOOOOO!")
                    print("RASOOOOOO GOLLLLLLLLLLLL!")
                else:
                    print("NO ELEGISTE NINGUNA OPCION!")
                    break
                
                    
            
                    



                

                
                
                 
                
                




            else:
                print("Has sido leal a tu club!")
                print("Ahora eres una leyenda!")
            

    
        
                  
            
            
else:
    print("Seleccionaste River! lamentablemente tu carrera se arruino debido a que no tuviste espacio en el plantel")
