class Tv:
    def __init__(self):
        self.canal = 10
        self.volume = 20
        self.mudo = False
    
    def mudar_canal(self, numero):
        self.canal = numero
        print(f"Canal alterado para {self.canal}")

    def alterar_volume(self, novo_volume):
        self.volume = novo_volume
        print(f"Volume alterado para {self.volume}")
    
    def alterar_mudo(self):
        self.mudo = not self.mudo
        print(f"Mudo: {self.mudo}")

tv_sala = Tv()
tv_quarto = Tv()

tv_sala.mudar_canal(40)
tv_sala.alterar_volume(5)
tv_sala.alterar_mudo()

tv_quarto.mudar_canal(100)
tv_quarto.alterar_volume(80)
tv_quarto.alterar_mudo()
tv_quarto.alterar_mudo()