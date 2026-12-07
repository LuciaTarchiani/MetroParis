import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._fermataPartenza = None
        self._fermataArrivo = None

    def handleCreaGrafo(self,e):
        self._model.buildGraphPesato()
        self._view.lst_result.controls.clear()

        self._view.lst_result.controls.append(
            ft.Text("Grafo correttamente creato")
        )
        self._view.lst_result.controls.append(
            ft.Text(f"il grafo è costituito da {self._model.get_numnodi()} nodi")
        )
        self._view.lst_result.controls.append(
            ft.Text(f"il grafo è costituito da {self._model.get_numarchi()} archi")
        )

        self._view.update_page()

    def handleCercaRaggiungibili(self,e):
        if self._fermataPartenza is None:
            self._view.lst_result.controls.clear()
            self._view.lst_result.controls.append(
                ft.Text("Attenzione non è stata selezionata una stazione di partenza", color = "red")
            )
            self._view.update_page()
            return

        nodi = self._model.getBFSNodesFromEdges(self._fermataPartenza)

        self._view.lst_result.controls.clear()
        self._view.lst_result.controls.append(
            ft.Text(f"Di seguito i nodi raggiungibili da {self._fermataPartenza}: in totale sono {len(nodi)}")
        )
        for n in nodi:
            self._view.lst_result.controls.append(
                ft.Text(n)
            )
        self._view.update_page()

    def handleTrovaPercorso(self, e):
        # recuperiamo le informazioni dalla view
        if self._fermataPartenza is None or self._fermataArrivo is None:
            self._view.lst_result.controls.clear()
            self._view.lst_result.controls.append(
                ft.Text("Attenzione: necessario selezionare fermate di partenza e arrivo", color = "red"))
            self._view.update_page()
            return

        totTime, path = self._model.getShortestPath(self._fermataPartenza, self._fermataArrivo)
        # se non viene trovato il cammino path sarà una lista vuota
        if path == []:
            self._view.lst_result.controls.clear()
            self._view.lst_result.controls.append(ft.Text(f"non ho trovato un cammino tra le stazioni {self._fermataPartenza} e {self._fermataArrivo}"))
            self._view.update_page()
            return
        self._view.lst_result.controls.clear()
        self._view.lst_result.controls.append(
            ft.Text(f"ho trovato un cammino tra le stazioni {self._fermataPartenza} e {self._fermataArrivo}"
                    f"che impiega {totTime} minuti")
        )
        self._view.lst_result.controls.append(ft.Text("di seguito la lista di fermate"))
        for v in path:
            self._view.lst_result.controls.append(
                ft.Text(v)
            )
        self._view.update_page()



    def loadFermate(self, dd: ft.Dropdown()):
        fermate = self._model.fermate

        if dd.label == "Stazione di Partenza":
            for f in fermate:
                dd.options.append(ft.dropdown.Option(text=f.nome,
                                                     data=f,
                                                     on_click=self.read_DD_Partenza))
        elif dd.label == "Stazione di Arrivo":
            for f in fermate:
                dd.options.append(ft.dropdown.Option(text=f.nome,
                                                     data=f,
                                                     on_click=self.read_DD_Arrivo))

    def read_DD_Partenza(self,e):
        print("read_DD_Partenza called ")
        if e.control.data is None:
            self._fermataPartenza = None
        else:
            self._fermataPartenza = e.control.data

    def read_DD_Arrivo(self,e):
        print("read_DD_Arrivo called ")
        if e.control.data is None:
            self._fermataArrivo = None
        else:
            self._fermataArrivo = e.control.data
