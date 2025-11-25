# ======================= ITENS =========================
class Arma:
    def __init__(self, nome, dano):
        self.nome = nome
        self.dano = dano
    def __str__(self):
        return f'{self.nome} - Dano de: {self.dano}'
    
class Pocao:
    def __init__(self, nome, cura):
        self.nome = nome
        self.cura = cura
    def __str__(self):
        return f'{self.nome} - Cura de: + {self.cura}'

class Inventário:
    def __init__(self):
        self.itens = []


    def adicionar_item (self, *itens):
        for item in itens:
            self.itens.append(item)
    
    def __str__(self):
        if not self.itens:
            return (f"\n==== INVENTÁRIO VAZIO ====\n")
        
        texto = f'\n======== INVENTÁRIO ========\n'
        for item in self.itens:
            texto += f'{item}\n'
        texto += '===================================\n'
        return texto

    
# ======================== CLASSE  ========================
class Personagem:
    def __init__(self, nome, vida, poder, arma, magia=0, precisão=0):
        self.nome = nome
        self.vida = vida
        self.poder = poder
        self.magia = magia
        self.precisão = precisão
        self.arma = None
        self.inventario = Inventário ()
        
    @property
    def vida(self):
        return self._vida

    @vida.setter
    def vida(self, novo_valor):
        if novo_valor <= 0:
            self._vida = 0
            print(f"{self.nome} está morto!")
        elif novo_valor > 100:
            self._vida = 100
        else:
            self._vida = novo_valor
        

    def __str__(self):
        return(
            f'========= PERSONAGEM =========\n'
            f'Nome:{self.nome}\n'
            f'Vida: {self.vida}\n'
            f'Poder: {self.poder}\n'
            f'Magia: {self.magia}\n'
            f'Precisão: {self.precisão}\n'
            f'Arma: {self.arma if self.arma else "nenhuma"}\n'
        )
    def equipar (self, arma):
        self.arma = arma
        print(f'\n'
            f"--> {self.nome} equipou {arma.nome} <--\n"
            f'__________________________________\n'
            )

    def atacar (self, alvo):
        if self.arma:
            dano_total = self.poder + self.arma.dano
            print(f'\n'
                f'{self.nome} ataca {alvo.nome} com {self.arma.nome} causando dano de {dano_total}!\n'
                f'_______________________________________\n'
                )
            alvo.receber_dano(dano_total)
        else:
            print(f"{self.nome} tenta atacar mas está desarmado!")

    def receber_dano(self, dano):
            print(f'{self.nome} recebeu {dano} de dano')
            self.vida -= dano
            print(f'Vida atual de {self.nome} : {self.vida}')
       

    def usar_pocao(self):
        for item in self.inventario.itens:
            if isinstance(item, Pocao):
                print(f'{self.nome} usou {item.nome} e curou {item.cura} de vida!')
                self.vida += item.cura
                print(f"Vida atual: {self.vida}")
                return
        print(f"{self.nome} não tem nenhuma poção para usar!")

    def esta_vivo(self):
        return self.vida > 0

# ====================== SUBCLASSES =================================

class Guerreiro(Personagem):
    def __init__(self, nome, vida, poder, arma):
        super().__init__(nome, vida, poder, arma, magia=0, precisão=0)

class Arqueiro(Personagem):
    def __init__(self, nome, vida, poder, arma, precisão):
        super().__init__(nome, vida, poder, arma, magia=0, precisão=precisão)

    def atacar(self, alvo):
        if self.arma:
            dano_total = self.precisão + self.arma.dano
            print(f'\n_________________________________________________________________________________________________\n'
                  f"\n{self.nome} atirou {self.arma.nome} com precisão de {self.precisão} atingindo {alvo.nome} causando dano de {dano_total}\n"
                  f"\n_________________________________________________________________________________________________\n")
            alvo.receber_dano(dano_total)
        else:
            print(f"{self.nome} está desarmado e não consegue atacar")


class Mago(Personagem):
    def __init__(self, nome, vida, poder, arma, magia):
        super().__init__(nome, vida, poder, arma, magia=magia, precisão=0)
    
    def atacar(self, alvo):
        if self.arma:
            dano_total = self.magia + self.arma.dano
            print(f'\n{self.nome} lança ataque em {alvo.nome} com {self.arma.nome} causando dano de {dano_total}\n'
                  f'______________________________')
            alvo.receber_dano(dano_total)
    
class Monstro(Personagem):
    def __init__(self, nome, vida, poder, arma):
        super().__init__(nome, vida, poder, arma, magia=0, precisão=0)
    
    @classmethod
    def goblin_padrao(cls):
        return cls(nome = "goblin", vida = 85, poder = 45, arma =machado)



#============= ITENS ============================
espada = Arma("Espada", 25)
arcoflecha = Arma("Arco e Flecha", 15)
cajado = Arma ("Cajado", 30)
machado = Arma("Machado", 30)
elixir = Pocao("Elixir de Cura fraco", 15)
elixir2 = Pocao("Elixir de Cura potente", 50)

#============ PERSONAGENS ============================

guerreiro = Guerreiro("Edyye", 100, 35, espada)
arqueiro = Arqueiro("Legolas", 100, 25, arcoflecha, precisão=15)
mago = Mago ("Dumbledore", 100, 35, cajado, magia=20)
goblin = Monstro ("Golum", 85, 15, machado)
g1 = Monstro.goblin_padrao()
g2 = Monstro.goblin_padrao()

# =============== INVENTÁRIO ===============
guerreiro.inventario.adicionar_item(espada, elixir, machado)
mago.inventario.adicionar_item(cajado, elixir, espada, elixir)
goblin.inventario.adicionar_item(elixir, cajado, machado)


#=============== EQUIPANDO =========================
guerreiro.equipar(espada)
arqueiro.equipar(arcoflecha)
mago.equipar(cajado)
goblin.equipar(machado)

#============== EXIBIÇÃO ===============
print(guerreiro)
print(guerreiro.inventario)
print(arqueiro)
print(arqueiro.inventario)
print(mago)
print(mago.inventario)
print(goblin)
print(goblin.inventario)

 #============= COMBATE =================

mago.atacar(goblin)
goblin.usar_pocao()
goblin.atacar(mago)
goblin.atacar(guerreiro)
mago.usar_pocao()
mago.atacar(goblin)
mago.atacar(g1)
arqueiro.atacar(g1)
guerreiro.atacar(g1)
print(goblin.esta_vivo())