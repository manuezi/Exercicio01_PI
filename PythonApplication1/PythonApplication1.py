while True:
    from Conversor import pe_para_metro
    from Conversor import pe_para_jarda
    from Conversor import metro_para_jarda
    from Conversor import metro_para_pe
    from Conversor import jarda_para_pe
    from Conversor import jarda_para_metro


    entradaUnidadeDeMedida1 = int(input("\nQual unidade de medida deseja converter? (Digite o número!)\n 1)Pé\n 2)Metro\n 3)Jarda\n\n"))
    entradaValor = float(input("\nQual o valor?\n\n"))


    if entradaUnidadeDeMedida1 == 1:
        entradaUnidadeDeMedida2 = int(input("\nPara qual unidade de medida deseja converter? (Digite o número!)\n 1)Metro\n 2)Jarda\n 0)Encerrar programa\n\n"))
        if entradaUnidadeDeMedida2 == 0:
            print("\nEncerrando o programa...")
            break

        if entradaUnidadeDeMedida2 == 1:
            peParaMetro = pe_para_metro(entradaValor)
            print ("\n" + str(peParaMetro) + "\n")

        if entradaUnidadeDeMedida2 == 2:
            peParaJarda = pe_para_jarda(entradaValor)
            print ("\n" + str(peParaJarda) + "\n")

    if entradaUnidadeDeMedida1 == 2:
        entradaUnidadeDeMedida2 = int(input("\nPara qual unidade de medida deseja converter? (Digite o número!)\n 1)Pé\n 2)Jarda\n 0)Encerrar programa\n\n"))
        if entradaUnidadeDeMedida2 == 0:
            print("\nEncerrando o programa...")
            break
 
        if entradaUnidadeDeMedida2 == 1:
            metroParaPe = metro_para_pe(entradaValor)
            print ("\n" + str(metroParaPe) + "\n")

        if entradaUnidadeDeMedida2 == 3:
            metroParaJarda = metro_para_jarda(entradaValor)
            print ("\n" + str(metroParaJarda) + "\n")

    if entradaUnidadeDeMedida1 == 3:
        entradaUnidadeDeMedida2 = int(input("\nPara qual unidade de medida deseja converter? (Digite o número!)\n 1)Pé\n 2)Metro\n 0)Encerrar programa\n\n"))
        if entradaUnidadeDeMedida2 == 0:
            print("\nEncerrando o programa...")
            break

        if entradaUnidadeDeMedida2 == 1:
            jardaParaPe = jarda_para_pe(entradaValor)
            print ("\n" + str(jardaParaPe) + "\n")

        if entradaUnidadeDeMedida2 == 2:
            jardaParaMetro = jarda_para_metro(entradaValor)
            print ("\n" + str(jardaParaMetro) + "\n")
