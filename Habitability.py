import tkinter as tk
from tkinter import ttk



def habitable():
    window = tk.Tk()
    window.title("Habitability Input Window")

    input_labels = ["Planet Pos from star", "Distance from star", "Luminosity of star", "Planet Mass"]
    for i, label in enumerate(input_labels):
        ttk.Label(window, text=label).grid(row=0, column=i, padx=10, pady=5, sticky='s')

    entries = {'Planet Pos from star': [], 'Distance from star': [], 'Luminosity of star': [], 'Planet Mass': []}

    def HabCalculations():
        for row in range(len(entries['Planet Pos from star'])):
            PPosFStar = entries['Planet Pos from star'][row].get()
            DFStar = entries['Distance from star'][row].get()
            LOStar = entries['Luminosity of star'][row].get()
            PMass = entries['Planet Mass'][row].get()
            print(f"{PPosFStar}, {DFStar}, {LOStar}, {PMass}")

    for row in range(1, 2):
        PPosFStar_var = tk.StringVar()
        PPosFStar_entry = ttk.Entry(window, textvariable=PPosFStar_var)
        PPosFStar_entry.grid(row=row, column=0, padx=10, pady=5)
        entries['Planet Pos from star'].append(PPosFStar_var)

        DFStar_var = tk.StringVar()
        DFStar_entry = ttk.Entry(window, textvariable=DFStar_var)
        DFStar_entry.grid(row=row, column=1, padx=10, pady=5)
        entries['Distance from star'].append(DFStar_var)

        LOStar_var = tk.StringVar()
        LOStar_entry = ttk.Entry(window, textvariable=LOStar_var)
        LOStar_entry.grid(row=row, column=2, padx=10, pady=5)
        entries['Luminosity of star'].append(LOStar_var)

        PMass_var = tk.StringVar()
        PMass_entry = ttk.Entry(window, textvariable=PMass_var)
        PMass_entry.grid(row=row, column=3, padx=10, pady=5)
        entries['Planet Mass'].append(PMass_var)

    submit_button = tk.Button(window, text="Submit", command=HabCalculations)
    submit_button.grid(row=14, column=0, columnspan=2, pady=10)

    window.mainloop()

habitable()
