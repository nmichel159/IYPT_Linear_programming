import random
import csv
import copy
import time
import csv
import lin_uhladne as linprog

# generovanie trojic a stvoric
def chunks(pole, pocet_stvoric):
    random.shuffle(pole)

    if pocet_stvoric == -1:
        n = len(pole)
        stvorclenne = 0

        if n % 3 == 1:
            stvorclenne = 1
        elif n % 3 == 2:
            stvorclenne = 2

        for i in range(stvorclenne*4, len(pole), 3):
            yield pole[i:i + 3]
        
        for i in range(0, stvorclenne*4, 4):
            yield pole[i:i + 4]
    else:
        for i in range(pocet_stvoric*4, len(pole), 3):
            yield pole[i:i + 3]
        
        for i in range(0, pocet_stvoric*4, 4):
            yield pole[i:i + 4]

def nacitaj_zo_suboru(nazov_suboru, pocet_predkol, pocet_stvoric, slovnik_timov):
    file = open("predrozvrh/"+nazov_suboru+".csv", "r")
    data = list(csv.reader(file, delimiter=","))
    file.close()

    # odstranit prazdne zoznamy
    for zoznam in data:
        if len(zoznam) < 1:
            data.remove(zoznam)

    pocet = pocet_predkol
    if len(data) < pocet_predkol:
        pocet = len(data)

    # previest na ciselne hodnoty pomocou slovnika timov, ak existuje
    if slovnik_timov != None:
        for j in range(pocet):
            for i in range(len(data[j])):
                for key in slovnik_timov.keys():
                    if slovnik_timov.get(key) == data[j][i]:
                        data[j][i] = key
    else:
        # previest na ciselne hodnoty
        for j in range(pocet):
            for i in range(len(data[j])):
                data[j][i] = int(data[j][i])
    
    # rozdelit timy do troj a stvorclennych druzstiev
    pocet_timov = len(data[0])

    stvorclenne = 0
    if pocet_stvoric == -1:
        if pocet_timov % 3 == 1:
            stvorclenne = 1
        elif pocet_timov % 3 == 2:
            stvorclenne = 2
    else:
        stvorclenne = pocet_stvoric

    kola = []
    for j in range(pocet):
        timy = []
        for i in range(0, len(data[j])-stvorclenne*4, 3):
            timy.append(data[j][i:i + 3])
    
        for i in range(len(data[j])-stvorclenne*4, len(data[j]) , 4):
            timy.append(data[j][i:i + 4])
        kola.append(timy)
    
    kola_csv = []
    if slovnik_timov != None:
        for kolo in kola:
            row = []
            for timy in kolo:
                group = []
                for tim in timy:
                    group.append(slovnik_timov.get(tim))
                row.append(group)
            kola_csv.append(row)
    else:
        kola_csv = copy.deepcopy(kola)
        
    print('kola: ', kola)
    print('kola_csv: ', kola_csv)

    return (pocet_timov,kola_csv,vytvorit_maticu_dostupnosti(pocet_timov+10, kola))

def nacitaj_zo_suboru_odstran_nepotrebne(nazov_suboru, vymazat_timy):
    file = open("nazvy_timy/"+nazov_suboru+".csv", "r")
    data = list(csv.reader(file, delimiter=","))
    file.close()

    timy = {}
    counter = 0  
    
    print(f'vymazat timy: {vymazat_timy} {len(vymazat_timy)}')

    if vymazat_timy != "":
        timy_na_vymazanie = vymazat_timy.split(";") 

        for tim in data[0]:
            if tim not in timy_na_vymazanie:
                timy[counter] = tim
                counter += 1
    else:
        for tim in data[0]:
            timy[counter] = tim
            counter += 1

    print('timy slovnik: ', timy)
    return timy

def vytvorit_maticu_dostupnosti(pocet_timov, kola):
    dostupnosti = []
    for i in range(pocet_timov):
        pole = []
        for j in range(pocet_timov):
            if i == j:
                pole.append(0)
            else:
                pole.append(1)
        dostupnosti.append(pole)


    
    for kolo in kola:
        for tim in kolo:
            for i in range(len(tim)):
                for j in range(len(tim)):
                    if i != j:
                        try:
                            dostupnosti[tim[i]][tim[j]] = 0
                        except TypeError:
                            continue


    return dostupnosti

def vytvorenie_default_dostupnosti(pocet_timov):
    dostupnosti=[]
    # 1 - este volne, 0 - uz pouzite - naplnenie pola dostupnosti
    for i in range(pocet_timov):
        pole = []
        for j in range(pocet_timov):
            if i == j:
                pole.append(0)
            else:
                pole.append(1)
        dostupnosti.append(pole)
    return dostupnosti

def vypocitat_pocet_dostupnosti(dostupnosti):
    pocet = 0

    for i in range(len(dostupnosti)):
        for j in range(len(dostupnosti)):
            if dostupnosti[i][j] == 1:
                pocet += 1
    return pocet

def pocitat(par_pocet_pred_kol,
            par_nazov_vstup_subor_kola,
            par_pocet_timov,
            par_nazov_vstup_subor_timy,
            par_vymazat_timy,
            par_pocet_kol,
            par_dlzka_vypoctu,
            par_hlbka_iter_stromu,
            par_nazov_vystup_suboru,
            par_pocet_trojclen_timov,
            par_pocet_stvorclen_timov,
            par_lin_prog):
    
    start_vypoctu = time.time()
    
    print("---------------------------------------------")
    print(f"par_pocet_pred_kol: {par_pocet_pred_kol}")
    print(f"par_nazov_vstup_subor_kola: {par_nazov_vstup_subor_kola}")
    print(f"par_pocet_timov: {par_pocet_timov}")
    print(f"par_nazov_vstup_subor_timy: {par_nazov_vstup_subor_timy}")
    print(f"par_vymazat_timy: {par_vymazat_timy}")
    print(f"par_pocet_kol: {par_pocet_kol}")
    print(f"par_dlzka_vypoctu: {par_dlzka_vypoctu}")
    print(f"par_hlbka_iter_stromu: {par_hlbka_iter_stromu}")
    print(f"par_nazov_vystup_suboru: {par_nazov_vystup_suboru}")
    print(f"par_pocet_trojclen_timov: {par_pocet_trojclen_timov}")
    print(f"par_pocet_stvorclen_timov: {par_pocet_stvorclen_timov}")
    print(f"par_lin_prog: {par_lin_prog}")
    print("---------------------------------------------")

    # vstup
    pocet_pred_kol = par_pocet_pred_kol
    nazov_vstup_subor_kola = par_nazov_vstup_subor_kola
    pocet_timov = par_pocet_timov
    nazov_vstup_subor_timy = par_nazov_vstup_subor_timy
    vymazat_timy = par_vymazat_timy
    pocet_kol = par_pocet_kol #- pocet_pred_kol 
    dlzka_vypoctu = par_dlzka_vypoctu
    hlbka_iter_stromu = par_hlbka_iter_stromu
    nazov_vystup_suboru = par_nazov_vystup_suboru
    lin_prog = par_lin_prog
    
    dostupnosti = []
    kola_csv = []
    dostupnosti_default = []
    nacitat_csv = False
    max_time = 200

    prac_timy = []
    prac_timy_default = []
    
    slovnik_timov = None
    
    povodny_pocet_timov = pocet_timov
    
    # nacitat pocet timov zo suboru a upravit pocet_timov na zaklade timov, ktore mam vymazat
    if len(nazov_vstup_subor_timy) > 0:
        slovnik_timov = nacitaj_zo_suboru_odstran_nepotrebne(nazov_vstup_subor_timy, vymazat_timy)
        prac_timy_default = list(slovnik_timov.keys())
        pocet_timov = len(prac_timy_default)
        if len(nazov_vstup_subor_kola) == 0:
            #dostupnosti_default = vytvorenie_default_dostupnosti(pocet_timov)zakomentovany riadok
            dostupnosti_default = vytvorenie_default_dostupnosti(pocet_timov)
    else:
        for i in range(pocet_timov):
            prac_timy_default.append(i)
        dostupnosti_default = vytvorenie_default_dostupnosti(pocet_timov)
        
        

    # nacitat predchadzajuce kolo zo suboru
    if len(nazov_vstup_subor_kola) > 0:
        pocet_timov, kola_csv, dostupnosti_default = nacitaj_zo_suboru(nazov_vstup_subor_kola, pocet_pred_kol, par_pocet_stvorclen_timov, slovnik_timov)

        nacitat_csv = True
    else:
        dostupnosti_default = vytvorenie_default_dostupnosti(pocet_timov)
        nacitat_csv = False

    prac_timy = copy.deepcopy(prac_timy_default)
    
    vstup_zastavovacie_kriterium=10**pocet_kol*5
    start_time = time.time()
    
    dostupnosti = copy.deepcopy(dostupnosti_default)
    pocet_dostupnosti = vypocitat_pocet_dostupnosti(dostupnosti)
    
    subor_zapis_rozdelenia = []
    
    if (par_pocet_trojclen_timov==-1):
        par_pocet_stvorclen_timov=len(prac_timy_default)%3
        par_pocet_trojclen_timov=len(prac_timy_default)//3-par_pocet_stvorclen_timov

    print(f'prac_timy_default = {prac_timy_default}')
    print(f'pocet_timov = {pocet_timov}')
    print(f'dostupnosti_default = {dostupnosti_default}')
    print(f'par_pocet_stvorclen_timov = {par_pocet_stvorclen_timov}')
    print(f'par_pocet_trojclen_timov = {par_pocet_trojclen_timov}')


    if not lin_prog:
        nove_dostupnosti, subor_zapis_rozdelenia = generovanie(max_time, prac_timy_default, dostupnosti_default, dostupnosti, vstup_zastavovacie_kriterium, prac_timy, par_pocet_stvorclen_timov, start_time, pocet_kol, par_nazov_vystup_suboru, start_vypoctu)
        
        zapis_do_suborov(par_nazov_vystup_suboru, subor_zapis_rozdelenia, prac_timy_default, slovnik_timov, kola_csv)
    else:
        if pocet_kol > 3:
            while 1:
                nove_dostupnosti, subor_zapis_rozdelenia = generovanie(max_time, prac_timy_default, dostupnosti_default, dostupnosti, vstup_zastavovacie_kriterium, prac_timy,
                                                                       par_pocet_stvorclen_timov, start_time, pocet_kol-3, par_nazov_vystup_suboru, start_vypoctu)


                if (par_pocet_trojclen_timov==-1):
                    par_pocet_stvorclen_timov=len(prac_timy_default)%3
                    par_pocet_trojclen_timov=len(prac_timy_default)//3-par_pocet_stvorclen_timov
                if (par_pocet_stvorclen_timov==-1):
                    par_pocet_stvorclen_timov=0
                par_pocet_trojclen_timov=int(par_pocet_trojclen_timov)
                par_pocet_stvorclen_timov=int(par_pocet_stvorclen_timov)
##                print('dostupnosti_default ',dostupnosti_default)
##                print('prac_timy_default ',prac_timy_default)
##                print('pocet_kol ', pocet_kol)
##                print('par_pocet_trojclen_timov', par_pocet_trojclen_timov)
##                print('par_pocet_stvorclen_timov ', par_pocet_stvorclen_timov)
                vysledok = linprog.calculate(nove_dostupnosti, prac_timy_default, 3, par_pocet_trojclen_timov, par_pocet_stvorclen_timov)

                if vysledok != 0:
                    vysledok += subor_zapis_rozdelenia

                    zapis_do_suborov(par_nazov_vystup_suboru, vysledok, prac_timy_default, slovnik_timov, kola_csv)
                    break
                
                        
        else:
##            print(subor_zapis_rozdelenia)
##            print('dostupnosti_default ',dostupnosti_default)
##            print('prac_timy_default ',prac_timy_default)
##            print('pocet_kol ', pocet_kol)
##            print('par_pocet_trojclen_timov', par_pocet_trojclen_timov)
##            print('par_pocet_stvorclen_timov ', par_pocet_stvorclen_timov)
            vysledok = linprog.calculate(dostupnosti_default, prac_timy_default, pocet_kol, par_pocet_trojclen_timov, par_pocet_stvorclen_timov)

            if vysledok == 0:
                print("error")
            else:
                
                zapis_do_suborov(par_nazov_vystup_suboru, vysledok, prac_timy_default, slovnik_timov, kola_csv)


def zapis_do_suborov(par_nazov_vystup_suboru, subor_zapis_rozdelenia, prac_timy_default, slovnik_timov, kola_csv):
        # ZAPIS DO SUBORU
        nazov = par_nazov_vystup_suboru
        
        subor_predkola_prevod = []
        
        # zapis kola_csv do suboru
        if len(kola_csv) > 0:
            ## predkola do txt
            subor = open("rozvrh/"+nazov+"_rozdelenia.txt",'a')
            subor.write("----------------PREDKOLA-------------------\n")
            for i in range(len(kola_csv)):
                subor.write(f'{i+1}.KOLO ->' + str(kola_csv[i])+"\n")
            subor.write("-------------------------------------------\n")
            subor.close()  
        
        if slovnik_timov != None:            
            subor_zapis_rozdelenia_prevod = []
            for kolo in subor_zapis_rozdelenia:
                row = []
                for skupina in kolo:
                    group = []
                    for tim in skupina:
                        group.append(slovnik_timov[tim])
                    row.append(group)
                subor_zapis_rozdelenia_prevod.append(row)

            ## losovania do txt
            subor = open("rozvrh/"+nazov+"_rozdelenia.txt",'a')
            subor.write("-------------------------------------------\n")
            for i in range(len(subor_zapis_rozdelenia_prevod)):
                subor.write(f'{i+1+len(subor_predkola_prevod)}.KOLO ->' + str(subor_zapis_rozdelenia_prevod[i])+"\n")
            subor.write("-------------------------------------------\n")
            subor.close()
    
            ## losovania do csv
            # open the file in the write mode
            f = open("predrozvrh/"+nazov+'_rozdelenia.csv', 'a')
    
            # create the csv writer
            writer = csv.writer(f)
            
            # write predkola
            if len(kola_csv) > 0:
                for kolol in (kola_csv):
                    row = []
                    for tim in kolol:
                        for clen in tim:
                            row.append(clen)
                    writer.writerow(row)
    
            # write a row to the csv file
            for kolol in (subor_zapis_rozdelenia_prevod):
                row = []
                for tim in kolol:
                    for clen in tim:
                        row.append(clen)
                writer.writerow(row)
    
            # close the file
            f.close()
    
            ## timy do csv
                    # open the file in the write mode
            f = open("nazvy_timy/" + nazov+'_timy.csv', 'a')
    
            # create the csv writer
            writer = csv.writer(f)
                    
            # write to the csv file
            prevod = []
            
            for i in prac_timy_default:
                prevod.append(slovnik_timov.get(i))
            writer.writerow(prevod)
    
            # close the file
            f.close()

        else:                 
            ## losovania do txt
            subor = open("rozvrh/"+nazov+"_rozdelenia.txt",'a')
            subor.write("-------------------------------------------\n")
            for i in range(len(subor_zapis_rozdelenia)):
                subor.write(f'{i+1+len(kola_csv)}.KOLO ->' + str(subor_zapis_rozdelenia[i])+"\n")
            subor.write("-------------------------------------------\n")
            subor.close()
    
            ## losovania do csv
            # open the file in the write mode
            f = open("predrozvrh/"+nazov+'_rozdelenia.csv', 'a')
    
            # create the csv writer
            writer = csv.writer(f)
    
            # write predkola
            if len(kola_csv) > 0:
                for kolol in (kola_csv):
                    row = []
                    for tim in kolol:
                        for clen in tim:
                            row.append(clen)
                    writer.writerow(row)
    
            # write a row to the csv file
            # write rozdelenia
            for kolol in (subor_zapis_rozdelenia):
                row = []
                for tim in kolol:
                    for clen in tim:
                        row.append(clen)
                writer.writerow(row)
    
            # close the file
            f.close()
    
            ## timy do csv
                    # open the file in the write mode
            f = open("nazvy_timy/"+nazov+'_timy.csv', 'a')
    
            # create the csv writer
            writer = csv.writer(f)
                    
            # write to the csv file
            writer.writerow(prac_timy_default)
    
            # close the file
            f.close()

def generovanie(max_time, prac_timy_default,
                dostupnosti_default, dostupnosti,
                vstup_zastavovacie_kriterium, prac_timy,
                par_pocet_stvorclen_timov, start_time,
                pocet_kol, par_nazov_vystup_suboru,
                start_vypoctu):
    subor_pocet_kol_maxima = []

    print("pocet kol: ",pocet_kol)
    
    while (time.time() - start_time) < max_time:

        #print(f">>>>>>>>>>>>>>>> GENEROVANIE <<<<<<<<<<<<<<<<<<")
        kolo = 1
        subor_zapis_rozdelenia = []

        # to budu iba indexy - naplnenie pola prac_timy
        prac_timy = copy.deepcopy(prac_timy_default)

        dostupnosti = copy.deepcopy(dostupnosti_default)
           
        pocet_dostupnosti = vypocitat_pocet_dostupnosti(dostupnosti)
        
        while pocet_dostupnosti > 0:
            if ((time.time() - start_time) >= max_time):
                break
            print(f'--------------{kolo}. kolo --------------')
            ziadna_nezhoda = False
            pocet_iteracii = 0
            
            while ziadna_nezhoda == False and pocet_iteracii < vstup_zastavovacie_kriterium:
                rozdelenie_timov = list(chunks(prac_timy, par_pocet_stvorclen_timov))
                
                vymazat_dostupnosti = []
                nespravne_rozdelenie = False
                
                for tim in rozdelenie_timov:
                    for i in range(len(tim)):
                        for j in range(len(tim)):
                            if i != j:
                                if dostupnosti[tim[i]][tim[j]] == 1:
                                    vymazat_dostupnosti.append((tim[i],tim[j]))
                                else:
                                    # potom toto rozdelenie timov je nespravne
                                    nespravne_rozdelenie = True
                                    break
                        if nespravne_rozdelenie:
                            break
                    if nespravne_rozdelenie:
                        break
                
                # ak vsetko sedi v rozdeleni na timy, tak spustit dalsie kolo a nastavit
                # tie dostupnosti ako uz nedostupne
                if not nespravne_rozdelenie:
                    ziadna_nezhoda = True
                    kolo += 1
                    for (i,j) in vymazat_dostupnosti:
                        dostupnosti[i][j] = 0
                        pocet_dostupnosti -= 1
                    subor_zapis_rozdelenia.append(rozdelenie_timov)
                    if(len(subor_zapis_rozdelenia)==pocet_kol):
                        pocet_iteracii=100000000000000000


                        ###aby kod bezal kratsie ale nic nebude zapisovat.................................
##                       # print(dostupnosti)
##                    if(len(subor_zapis_rozdelenia)==pocet_kol):###aby kod bezal kratsie ale nic nebude zapisovat.................................
##                       # print(dostupnosti)
##
##                        return dostupnosti

                else:
                    pocet_iteracii += 1

            if pocet_iteracii >= vstup_zastavovacie_kriterium:
                break

        if  len(subor_zapis_rozdelenia) > 0 and pocet_kol<=len(subor_zapis_rozdelenia):
##            # ZAPIS DO SUBORU
##            if len(par_nazov_vystup_suboru) > 0:
##                nazov = par_nazov_vystup_suboru
##                subor = open(nazov+"_kola.txt",'a')
##                subor.write(str(kolo-1)+"\n")
##                subor.close()
##
##                subor = open(nazov+"_rozdelenia.txt",'a')
##                subor.write("-------------------------------------------\n")
##                for i in range(len(subor_zapis_rozdelenia)):
##                    subor.write(f'{i+1}.KOLO ->' + str(subor_zapis_rozdelenia[i])+"\n")
##                subor.write("-------------------------------------------\n")
##                subor.close()
##
##                # open the file in the write mode
##                f = open(nazov+'.csv', 'a')
##
##                # create the csv writer
##                writer = csv.writer(f)
##                
##                # write a row to the csv file
##                for kolol in (subor_zapis_rozdelenia):
##                    row = []
##                    for tim in kolol:
##                        for clen in tim:
##                            row.append(clen)
##                    writer.writerow(row)
##
##                # close the file
##                f.close()
            return (dostupnosti, subor_zapis_rozdelenia)

            subor_zapis_rozdelenia = []
            subor_pocet_kol_maxima.append(kolo)
            break
        else:
            subor_zapis_rozdelenia = []

    return time.time() - start_vypoctu



         
            
            
                        

