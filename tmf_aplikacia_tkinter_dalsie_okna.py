from tkinter import *
from tkinter import messagebox
import random
import csv
import copy
import time
import logika_pre_aplikaciu

class Vstupy:
    def __init__(self, pocet_kol, dlzka_vypoctu, hlbka_iterac_stromu, nazov_vystup_suboru):
        self.pocet_kol = pocet_kol
        self.dlzka_vypoctu = dlzka_vypoctu
        self.hlbka_iterac_stromu = hlbka_iterac_stromu
        self.nazov_vystup_suboru = nazov_vystup_suboru

class Logika:
    def __init__(self):
        self.pocet_pred_kol = 0
        self.nazov_vstup_subor_kola = ""
        self.pocet_timov = 0
        self.nazov_vstup_subor_timy = ""
        self.vymazat_timy = ""
        self.pocet_kol = 0
        self.dlzka_vypoctu = 200
        self.hlbka_iter_stromu = 100000 # (10**pocet_kol)
        self.nazov_vystup_suboru = ""
        self.pocet_trojclen_timov = -1
        self.pocet_stvorclen_timov = -1
        self.lin_prog = False

    def losovanie(self):
        logika_pre_aplikaciu.pocitat(self.pocet_pred_kol,
                                     self.nazov_vstup_subor_kola,
                                     self.pocet_timov,
                                     self.nazov_vstup_subor_timy,
                                     self.vymazat_timy,
                                     self.pocet_kol,
                                     self.dlzka_vypoctu,
                                     self.hlbka_iter_stromu,
                                     self.nazov_vystup_suboru,
                                     self.pocet_trojclen_timov,
                                     self.pocet_stvorclen_timov,
                                     self.lin_prog)

class Vymazat_timy:
    def __init__(self, update, zoznam_timov):
        self.top = Toplevel()
        vyska_okna = 100+len(zoznam_timov)*30
        self.top.geometry(f"450x{vyska_okna}")
        self.top.title("Vymazať tímy zo zoznamu")
        self.top.resizable(False, False)
        
        self.frame = Frame(self.top)
        self.update = update

        self.zoznam = zoznam_timov

        self.var_stavy = []

##        v = Scrollbar(self.top, orient='vertical')
##        v.pack(side = RIGHT, fill = Y)
##        v.config(command=self.frame.yview)

        for i in range(len(zoznam_timov)):
            stav = IntVar()
            stav.set(1)
            check = Checkbutton(self.top, text = str(zoznam_timov[i]), variable = stav, font = "Calibri 13")
            check.place(x = 10, y = 10 + i*30)
            self.var_stavy.append(stav)

        btn_potvrdit = Button(self.top, font = "Calibri 15 bold", width = 20,
                                   text = "Potvrdiť zmeny",
                                   command = self.potvrdit_zmeny)
        btn_zrusit = Button(self.top, font = "Calibri 15 bold", width = 20,
                                   text = "Zrušiť",
                                   command = self.zrusit)

        btn_potvrdit.place(x = 10, y = vyska_okna-50)
        btn_zrusit.place(x = 230, y = vyska_okna-50)

    def potvrdit_zmeny(self):
        zoznam_na_vymazanie = []
        for i in range(len(self.zoznam)):
            if self.var_stavy[i].get() == 0:
                zoznam_na_vymazanie.append(self.zoznam[i])
        
        self.update(zoznam_na_vymazanie)
        self.top.destroy()

    def zrusit(self):
        self.update([])
        self.top.destroy()


class Rozsirene_nastavenia:
    def __init__(self, update,
                 predvolena_dlzka_vypoctu,
                 predvolena_hlbka_iterac_stromu,
                 pocet_trojclen_timov,
                 pocet_stvorclen_timov,
                 lin_prog):
        
        self.top = Toplevel()
        self.top.geometry("450x330")
        self.top.title("Rozšírené nastavenia")
        self.top.resizable(False, False)
        
        self.frame = Frame(self.top)
        self.update = update

        ## LABELS
        label_dlzka_vypoctu = Label(self.top, font = "Calibri 13",
                                         text = "Dĺžka výpočtu [ms]: ").place(x = 10, y = 10)
        label_hlbka_iterac_stromu = Label(self.top, font = "Calibri 13",
                                         text = "Hĺbka iterač. stromu: ").place(x = 10, y = 40)

        label_pocet_trojclen_timov = Label(self.top, font = "Calibri 13",
                                         text = "Počet 3-členných tímov: ").place(x = 10, y = 90)
        label_pocet_stvor_timov = Label(self.top, font = "Calibri 13",
                                         text = "Počet 4-členných tímov: ").place(x = 10, y = 120)

        ## VARIABLES of ENTRIES
        self.var_dlzka_vypoctu = StringVar()
        self.var_hlbka_iterac_stromu = StringVar()

        self.predvolena_dlzka_vypoctu = predvolena_dlzka_vypoctu
        self.predvolena_hlbka_iterac_stromu = predvolena_hlbka_iterac_stromu

        self.var_dlzka_vypoctu.set(predvolena_dlzka_vypoctu)
        self.var_hlbka_iterac_stromu.set(predvolena_hlbka_iterac_stromu)

        ## ENTRIES
        entry_dlzka_vypoctu = Entry(self.top, font = "Calibri 13", width = 25,
                                              textvariable = self.var_dlzka_vypoctu)
        entry_hlbka_iterac_stromu = Entry(self.top, font = "Calibri 13", width = 25,
                                              textvariable = self.var_hlbka_iterac_stromu)

        entry_dlzka_vypoctu.place(x = 200, y = 10)
        entry_hlbka_iterac_stromu.place(x = 200, y = 40)

        ## SPINBOXES
        self.var_pocet_trojclen_timov = StringVar()
        self.var_pocet_stvorclen_timov = StringVar()

        self.var_pocet_trojclen_timov.set(str(pocet_trojclen_timov))
        self.var_pocet_stvorclen_timov.set(str(pocet_stvorclen_timov))
        
        sb_tri = Spinbox(self.top,textvariable=self.var_pocet_trojclen_timov,
                         font = "Calibri 13", width=10, from_=0,to=100)
        sb_styri = Spinbox(self.top,textvariable=self.var_pocet_stvorclen_timov,
                           font = "Calibri 13", width=10, from_=0,to=100)

        sb_tri.place(x = 250, y = 90)
        sb_styri.place(x = 250, y = 120)
        
        ## LABEL
        self.label_sposob_vypoctu = Label(self.top, font = "Calibri 14 bold",
                                              text = "Spôsob výpočtu: ").place(x = 10, y = 160)

        ## RADIOBUTTONS
        self.linear_programovanie = True

        self.var_sposob_vypoctu = IntVar()
        self.var_sposob_vypoctu.set(2)
        
        if not lin_prog:
            self.linear_programovanie = False
            self.var_sposob_vypoctu.set(1)

        self.radiobtn_nahodny_sposob = Radiobutton(self.top, text = "náhodný spôsob",
                                                variable = self.var_sposob_vypoctu, value = 1, font = "Calibri 13",
                                                command = self.change_value_linear_programovanie)
        self.radiobtn_linear_prog = Radiobutton(self.top, text = "lineárne programovanie (LP)",
                                                variable = self.var_sposob_vypoctu, value = 2, font = "Calibri 13",
                                                command = self.change_value_linear_programovanie)

        self.radiobtn_nahodny_sposob.place(x = 10, y = 190)
        self.radiobtn_linear_prog.place(x = 10, y = 220)


        ## BUTTONS
        btn_potvrdit = Button(self.top, font = "Calibri 15 bold", width = 20,
                                   text = "Potvrdiť zmeny",
                                   command = self.potvrdit_zmeny)
        btn_zrusit = Button(self.top, font = "Calibri 15 bold", width = 20,
                                   text = "Zrušiť",
                                   command = self.zrusit)

        btn_potvrdit.place(x = 10, y = 270)
        btn_zrusit.place(x = 230, y = 270)

    def potvrdit_zmeny(self):
        self.update(self.var_dlzka_vypoctu.get(),
                    self.var_hlbka_iterac_stromu.get(),
                    self.var_pocet_trojclen_timov.get(),
                    self.var_pocet_stvorclen_timov.get(),
                    self.linear_programovanie)
        self.top.destroy()

    def zrusit(self):
        self.update(self.predvolena_dlzka_vypoctu, self.predvolena_hlbka_iterac_stromu, 0, 0, False)
        self.top.destroy()

    def change_value_linear_programovanie(self):
        if self.var_sposob_vypoctu.get() == 1:
            self.linear_programovanie = False
        elif self.var_sposob_vypoctu.get() == 2:
            self.linear_programovanie = True

class Okno:
    def __init__(self,master):
        self.master = master
        self.master.geometry("600x720")
        self.master.title("IYPT")
        self.master.resizable(False, False)

        self.logika = Logika()

        ## OBJEKT pre predvolene vstupne hodnoty
        self.predvolene_hodnoty = Vstupy(10,200,10000,"losovanie_kol")

        self.rozsirene_nastavenia = None
        self.vymazat_timy = None
        self.timy = {}

        ## FOTO
        ikona = PhotoImage(file = "iypt2.png")
        self.master.iconphoto(False, ikona)

        ## LABELFRAMES
        self.wrapper1 = LabelFrame(self.master, text= "Nahrať vylosované kolá",
                                   height = 320, font = "Calibri 13 bold")
        self.wrapper3 = LabelFrame(self.master, text= "Zadávanie vstupných parametrov",
                                   height = 260, font = "Calibri 13 bold")
        
        self.wrapper1_1 = LabelFrame(self.wrapper1, text= "Načítanie losovaní",
                                   height = 120, font = "Calibri 13 bold")
        self.wrapper1_2 = LabelFrame(self.wrapper1, text= "Načítanie názvov tímov",
                                   height = 120, font = "Calibri 13 bold")

        self.wrapper1.pack(fill = "both", padx= 20, pady = 10)
        
        self.wrapper1_1.pack(fill = "both", padx= 20, pady = (120,0))
        self.wrapper1_2.pack(fill = "both", padx= 20, pady = 10)
        self.wrapper3.pack(fill = "both", padx= 20, pady = 10)

        ## RADIOBUTTONS pre nacitanie kol
        self.var_nacitat_csv_kola = IntVar()
        self.var_nacitat_csv_kola.set(2)

        self.radiobtn_nacitat_csv = Radiobutton(self.wrapper1, text = "nenačítať dáta zo súboru CSV",
                                                variable = self.var_nacitat_csv_kola, value = 2, font = "Calibri 15",
                                                command = self.kontrola_radiobtn)
        self.radiobtn_nenacitat_csv = Radiobutton(self.wrapper1, text = "načítať dáta zo súboru CSV",
                                                variable = self.var_nacitat_csv_kola, value = 1, font = "Calibri 15",
                                                command = self.kontrola_radiobtn)

        self.radiobtn_nacitat_csv.place(x = 10, y = 10)
        self.radiobtn_nenacitat_csv.place(x = 10, y = 80)

        ## LABELS pre CSV kola
        self.label_nazov_vstup_suboru_kola = Label(self.wrapper1_1, font = "Calibri 13",
                                              text = "Názov vstupného súboru (bez .csv): ").place(x = 5, y = 10)
        self.label_pocet_predlosovani_kola = Label(self.wrapper1_1, font = "Calibri 13",
                                              text = "Počet načítaných kôl: ").place(x = 5, y = 40)

        ## ENTRY pre CSV kola
        self.var_nazov_csv_kola = StringVar()
        self.var_pocet_pred_kol = StringVar()
        
        self.entry_nazov_vstup_suboru_kola = Entry(self.wrapper1_1, state = "disabled",font = "Calibri 13",
                                              width = 24, textvariable = self.var_nazov_csv_kola)       
        self.entry_pocet_predlosovani = Entry(self.wrapper1_1, state = "disabled", font = "Calibri 13",
                                              width = 24, textvariable = self.var_pocet_pred_kol)

        self.entry_nazov_vstup_suboru_kola.place(x = 280, y = 10)
        self.entry_pocet_predlosovani.place(x = 280, y = 40)

        ## LABELS pre CSV timy
        self.label_nazov_vstup_suboru_timy = Label(self.wrapper1_2, font = "Calibri 13",
                                              text = "Názov vstupného súboru (bez .csv): ").place(x = 5, y = 10)
        self.label_pocet_timov = Label(self.wrapper1, font = "Calibri 13",
                                              text = "Počet tímov: ").place(x = 50, y = 50)

        ## ENTRY pre CSV timy
        self.var_nazov_csv_timy = StringVar()
        self.var_pocet_timov = StringVar()
        self.var_vymazat_timy = StringVar()
              
        self.entry_pocet_timov = Entry(self.wrapper1, state = "normal", font = "Calibri 13",
                                              width = 25, textvariable = self.var_pocet_timov)
        self.entry_nazov_vstup_suboru_timy = Entry(self.wrapper1_2, state = "disabled",font = "Calibri 13",
                                              width = 24, textvariable = self.var_nazov_csv_timy) 

        self.entry_pocet_timov.place(x = 320, y = 50)
        self.entry_nazov_vstup_suboru_timy.place(x = 280, y = 10)

        ## BUTTON pre vymazanie timov
        self.btn_vymazat_timy = Button(self.wrapper1_2, font = "Calibri 13 bold", width = 40,
                                   text = "Načítať tímy",
                                       state = 'disabled',
                                   command = self.okno_zobrazenia_timov)
        self.btn_vymazat_timy.place(x = 80, y = 50)

        ## LABELS pre nacitanie vstupnych udajov
        self.label_pocet_kol = Label(self.wrapper3, font = "Calibri 13",
                                         text = "Počet vygenerovaných kôl: ").place(x = 10, y = 10)
        self.label_nazov_vystup_suboru = Label(self.wrapper3, font = "Calibri 13",
                                         text = "Názov výstupného súboru (bez .csv): ").place(x = 10, y = 40)

        ## ENTRY pre nacitanie vstupnych udajov
        self.var_pocet_kol = StringVar()
        self.var_dlzka_vypoctu = StringVar()
        self.var_hlbka_iterac_stromu = StringVar()
        self.var_nazov_vystup_suboru = StringVar()
        
        self.entry_pocet_kol = Entry(self.wrapper3, font = "Calibri 13", width = 25,
                                              textvariable = self.var_pocet_kol)
        self.entry_nazov_vystup_suboru = Entry(self.wrapper3, font = "Calibri 13", width = 25,
                                              textvariable = self.var_nazov_vystup_suboru)

        self.entry_pocet_kol.place(x = 320, y = 10)
        self.entry_nazov_vystup_suboru.place(x = 320, y = 40)

        ## BUTTONY
        self.btn_nastavit_rozsirene = Button(self.wrapper3, font = "Calibri 15 bold", width = 53,
                                   text = "Rozšírené nastavenia",
                                   command = self.nastavit_rozsirene_parametre)
        self.btn_nastavit_predvolene_hodnoty = Button(self.wrapper3, font = "Calibri 15 bold", width = 25,
                                   text = "Nastaviť predvolené hodnoty",
                                   command = self.nastavit_predvolene_hodnoty)
        self.btn_vymazat_hodnoty = Button(self.wrapper3, font = "Calibri 15 bold", width = 25,
                                   text = "Vymazať hodnoty",
                                   command = self.vymazat_hodnoty_entry)
        self.btn_spustit_losovanie = Button(self.wrapper3, font = "Calibri 15 bold", width = 53,
                                   text = "Spustiť losovanie", command = self.spustit_losovanie)
        
        self.btn_nastavit_rozsirene.place(x = 10, y = 80)
        self.btn_nastavit_predvolene_hodnoty.place(x = 10, y = 130)
        self.btn_vymazat_hodnoty.place(x = 290, y = 130)
        self.btn_spustit_losovanie.place(x = 10, y = 180)

        self.var_pocet_trojclen_timov = StringVar()
        self.var_pocet_stvorclen_timov = StringVar()
        self.var_lin_prog = IntVar()
        self.var_lin_prog.set(1)
        
    def validacia_celociselneho_vstupu(self, hodnota, nazov):
        try:
            hodnota = int(hodnota)
            return True
        except ValueError:
            messagebox.showerror(title = f"Nesprávny typ - {nazov}",message = f"Hodnota v sekcii \'{nazov}\' musí byť celočíselná.")
            self.master.focus()
            return False

    def validacia_existencie_suboru(self, nazov,cislo):
        try:
            if (cislo==0):
                subor = open("predrozvrh/"+nazov+".csv",'r')
            else:
                subor = open("nazvy_timy/"+nazov+".csv",'r')
                
            subor.close()
            return True
        except FileNotFoundError:
            messagebox.showerror(title = "Súbor neexistuje",message = f"V danom adresári sa nenachádza súbor s názvom {nazov}.csv.")
            self.master.focus()
            return False    
    
    def spustit_losovanie(self):
        spustit = True
        
        pocet_pred_kol = self.var_pocet_pred_kol.get()
        if pocet_pred_kol != "":
            if self.validacia_celociselneho_vstupu(pocet_pred_kol, 'Počet načítaných kôl'):
                self.logika.pocet_pred_kol = int(pocet_pred_kol)
            else:
                spustit = False

        nazov_suboru = self.var_nazov_csv_kola.get()
        if nazov_suboru != "":
            if self.validacia_existencie_suboru(nazov_suboru,0):
                self.logika.nazov_vstup_subor_kola = nazov_suboru
            else:
                spustit = False

        pocet_timov = self.var_pocet_timov.get()
        if pocet_timov != "":
            if self.validacia_celociselneho_vstupu(pocet_timov, 'Počet tímov'):
                self.logika.pocet_timov = int(pocet_timov)
            else:
                spustit = False

        nazov_suboru = self.var_nazov_csv_timy.get()
        if nazov_suboru != "":
            if self.validacia_existencie_suboru(nazov_suboru,1):
                self.logika.nazov_vstup_subor_timy = nazov_suboru
            else:
                spustit = False

        if self.var_vymazat_timy.get() != "":
            self.logika.vymazat_timy = self.var_vymazat_timy.get()

        pocet_kol = self.var_pocet_kol.get()
        if pocet_kol != "":
            if self.validacia_celociselneho_vstupu(pocet_kol, 'Počet kôl'):
                self.logika.pocet_kol = int(pocet_kol)
            else:
                spustit = False

        dlzka_vypoctu = self.var_dlzka_vypoctu.get()
        if dlzka_vypoctu != "":
            if self.validacia_celociselneho_vstupu(dlzka_vypoctu, 'Dĺžka výpočtu'):
                self.logika.dlzka_vypoctu = int(dlzka_vypoctu)
            else:
                spustit = False

        hlbka_iter_stromu = self.var_hlbka_iterac_stromu.get()
        if hlbka_iter_stromu != "":
            if self.validacia_celociselneho_vstupu(hlbka_iter_stromu, 'Hĺbka iteračného cyklu'):
                self.logika.hlbka_iter_stromu = int(hlbka_iter_stromu)
            else:
                spustit = False

        nazov_suboru = self.var_nazov_vystup_suboru.get()
        if nazov_suboru != "":
            self.logika.nazov_vystup_suboru = self.var_nazov_vystup_suboru.get()

        self.logika_pocet_trojclen_timov = -1
        self.logika.pocet_stvorclen_timov = -1

        if self.var_pocet_trojclen_timov.get() != "" and self.var_pocet_trojclen_timov.get() != str(0):
            self.logika.pocet_trojclen_timov = int(self.var_pocet_trojclen_timov.get())
        
        if self.var_pocet_stvorclen_timov.get() != "" and self.var_pocet_stvorclen_timov.get() != str(0):
            self.logika.pocet_stvorclen_timov = int(self.var_pocet_stvorclen_timov.get())
            
        self.logika.lin_prog = self.var_lin_prog.get()

##        self.logika.pocet_pred_kol = 0
##        self.logika.nazov_vstup_subor_kola = ""
##        self.logika.pocet_timov = 10
##        self.logika.nazov_vstup_subor_timy = ""
##        self.logika.vymazat_timy = "2"
##        self.logika.pocet_kol = 2
####        self.logika.dlzka_vypoctu = 200
####        self.logika.hlbka_iter_stromu = 100000 # (10**pocet_kol)
##        self.logika.nazov_vystup_suboru = "10"
        
        if spustit:
            ## LOSOVANIE
            self.logika.losovanie()
                
            ## VYPIS INFORMACIE O UKONCENI LOSOVANIE
            messagebox.showinfo(title = "Ukončenie losovania",message = "Losovanie sa úspešne skončilo.")
            self.master.focus()

    def okno_zobrazenia_timov(self):
        if self.var_nazov_csv_timy.get() != "":
            self.timy = logika_pre_aplikaciu.nacitaj_zo_suboru_odstran_nepotrebne(self.var_nazov_csv_timy.get(),"")
            self.vymazat_timy = Vymazat_timy(self.update_vymazat_timy, self.timy)

    def nastavit_rozsirene_parametre(self):
        dlzka_vypoctu, hlbka_iterac_stromu, pocet_trojclen_timov, pocet_stvorclen_timov, linear_prog = 0,0,0,0, True
        if self.var_dlzka_vypoctu.get() == "" or self.var_dlzka_vypoctu.get() == self.predvolene_hodnoty.dlzka_vypoctu:
            dlzka_vypoctu = self.predvolene_hodnoty.dlzka_vypoctu
        else:
            dlzka_vypoctu = self.var_dlzka_vypoctu.get()

        if self.var_hlbka_iterac_stromu.get() == "" or self.var_hlbka_iterac_stromu.get() == self.predvolene_hodnoty.hlbka_iterac_stromu:
            hlbka_iterac_stromu = self.predvolene_hodnoty.hlbka_iterac_stromu
        else:
            hlbka_iterac_stromu = self.var_hlbka_iterac_stromu.get()

        if self.var_pocet_trojclen_timov.get() != "":
            pocet_trojclen_timov = self.var_pocet_trojclen_timov.get()

        if self.var_pocet_stvorclen_timov.get() != "":
            pocet_stvorclen_timov = self.var_pocet_stvorclen_timov.get()

        if self.var_lin_prog.get() == 0 or self.var_lin_prog.get() == 1:
            linear_prog = self.var_lin_prog.get()
            
        pocet_timov = 0
        if self.var_pocet_timov.get() != "":
            pocet_timov = int(self.var_pocet_timov.get())
        elif len(self.timy) != 0:
            pocet_timov = len(self.timy)
        elif self.var_nazov_csv_timy.get() != "":
            self.timy = logika_pre_aplikaciu.nacitaj_zo_suboru_odstran_nepotrebne(self.var_nazov_csv_timy.get(),"")
            pocet_timov = len(self.timy)

        pocet_stvorclen_timov = pocet_timov % 3
        pocet_trojclen_timov = pocet_timov//3 - pocet_stvorclen_timov
        
        self.rozsirene_nastavenia = Rozsirene_nastavenia(self.update_rozsirene_nastavenia, dlzka_vypoctu, hlbka_iterac_stromu,
                                                         pocet_trojclen_timov, pocet_stvorclen_timov, linear_prog)
        

    def update_rozsirene_nastavenia(self, dlzka_vypoctu, hlbka_iter_stromu, pocet_trojclen_timov, pocet_stvor_timov, linear_prog):
        if dlzka_vypoctu != "":
            self.var_dlzka_vypoctu.set(int(dlzka_vypoctu))
        if hlbka_iter_stromu != "":
            self.var_hlbka_iterac_stromu.set(int(hlbka_iter_stromu))
        if pocet_trojclen_timov != 0 or pocet_stvor_timov != 0:
            self.var_pocet_trojclen_timov.set(int(pocet_trojclen_timov))
            self.var_pocet_stvorclen_timov.set(int(pocet_stvor_timov))
        self.var_lin_prog.set(int(linear_prog))
    
    def update_vymazat_timy(self, zoznam_vymazanych_timov):
        print(f"update_vymazat_timy: {zoznam_vymazanych_timov}")
        if len(zoznam_vymazanych_timov) == 0:
            self.var_vymazat_timy.set("")
        elif len(zoznam_vymazanych_timov) == 1:
            self.var_vymazat_timy.set(str(zoznam_vymazanych_timov[0]))
        else:
            retazec = ""
            for i in range(len(zoznam_vymazanych_timov)-1):
                retazec += str(zoznam_vymazanych_timov[i]) + ";"
            retazec += str(zoznam_vymazanych_timov[len(zoznam_vymazanych_timov)-1])
            self.var_vymazat_timy.set(retazec)        

    def kontrola_radiobtn(self):
        # ak chceme nacitat data zo csv, nech sa enable prislusne komponenty - entry
        if self.var_nacitat_csv_kola.get() == 1:
            self.entry_nazov_vstup_suboru_kola.config(state = NORMAL)
            self.entry_pocet_predlosovani['state'] = "normal"
            
            self.entry_nazov_vstup_suboru_timy.config(state = NORMAL)
            self.entry_pocet_timov['state'] = "disabled"
            self.btn_vymazat_timy['state'] = "normal"
            
        elif self.var_nacitat_csv_kola.get() == 2:
            self.entry_nazov_vstup_suboru_kola['state'] = "disabled"
            self.entry_pocet_predlosovani['state'] = "disabled"
            
            self.btn_vymazat_timy['state'] = "disabled"
            self.entry_nazov_vstup_suboru_timy['state'] = "disabled"
            self.entry_pocet_timov['state'] = "normal"

    def nastavit_predvolene_hodnoty(self):
        self.var_pocet_kol.set(self.predvolene_hodnoty.pocet_kol)
        self.var_dlzka_vypoctu.set(self.predvolene_hodnoty.dlzka_vypoctu)
        self.var_hlbka_iterac_stromu.set(self.predvolene_hodnoty.hlbka_iterac_stromu)
        self.var_nazov_vystup_suboru.set(self.predvolene_hodnoty.nazov_vystup_suboru)
        self.var_pocet_trojclen_timov.set("")
        self.var_pocet_stvorclen_timov.set("")

    def vymazat_hodnoty_entry(self):
        self.var_nacitat_csv_kola.set(2)
        self.kontrola_radiobtn_kola()

        self.var_nacitat_csv_timy.set(2)
        self.kontrola_radiobtn_timy()
        
        self.var_nazov_csv_kola.set("")
        self.var_pocet_pred_kol.set("")
        
        self.var_nazov_csv_timy.set("")
        self.var_pocet_timov.set("")
        self.var_vymazat_timy.set("")
        
        self.var_pocet_kol.set("")
        #self.var_dlzka_vypoctu.set("")
        #self.var_hlbka_iterac_stromu.set("")
        self.var_nazov_vystup_suboru.set("")

        self.var_dlzka_vypoctu.set(self.predvolene_hodnoty.dlzka_vypoctu)
        self.var_hlbka_iterac_stromu.set(self.predvolene_hodnoty.hlbka_iterac_stromu)

        self.var_pocet_trojclen_timov.set("")
        self.var_pocet_stvorclen_timov.set("")

def main():
    root = Tk()
    myGUI = Okno(root)
    root.mainloop()

if __name__ == "__main__":
    main()
