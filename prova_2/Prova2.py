# 1) Construa a classe Torre e a classe Apartamento. A classe Torre deve possuir os atributos id, nome e endereço. A classe Apartamento deve conter os atributos, id, número do
# apartamento, número da vaga de garagem e torre.
#imagem.png esta a base para a contrução do algoritmo
# 2) Este condomínio, não possui vagas de garagem para todos os apartamentos. Isso faz com que exista uma fila de espera por vagas. Implemente uma fila de espera que contenha os métodos para adicionar
# apartamentos na fila, retirar apartamentos informando o número da vaga que este apartamento receberá e um método para imprimir a fila de espera.
# 3) Construa um menu de opções ao usuário, com as funcionalidades do algoritmo. 

#Construa uma função que possa ser utilizada com a função MAP do Python. Utilize esta função através da função MAP

class Torre:
    def __init__(self, id_torre, nome, endereco):
        self.id = id_torre
        self.nome = nome
        self.endereco = endereco

    def __str__(self):
        return self.nome

class Apartamento:
    def __init__(self, id_apt, numero, torre):
        self.id = id_apt
        self.numero = numero
        self.torre = torre
        self.vaga = None
        self.proximo = None

    def __str__(self):
        txt_vaga = f"Vaga: {self.vaga}" if self.vaga else "Aguardando Vaga"
        return f"[ID: {self.id}] Apt: {self.numero} - {self.torre.nome} | {txt_vaga}"

class FilaDeEspera:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def adicionar(self, apartamento):
        if self.inicio is None:
            self.inicio = apartamento
            self.fim = apartamento
        else:
            self.fim.proximo = apartamento
            self.fim = apartamento
        print(f"Apartamento {apartamento.numero} entrou na fila.")

    def retirar(self, numero_vaga):
        if self.inicio is None:
            print("A fila está vazia.")
            return None

        apto_atendido = self.inicio
        apto_atendido.vaga = numero_vaga
        
        self.inicio = self.inicio.proximo
        
        if self.inicio is None:
            self.fim = None
        
        apto_atendido.proximo = None

        print(f"Apartamento {apto_atendido.numero} saiu da fila e assumiu a vaga {numero_vaga}.")
        return apto_atendido

    def imprimir(self):
        if self.inicio is None:
            print("Fila vazia.")
            return

        print("--- Fila de Espera ---")
        atual = self.inicio
        posicao = 1
        while atual is not None:
            print(f"{posicao}º - {atual}")
            atual = atual.proximo
            posicao += 1
        print("----------------------")

def main():
    torre_a = Torre(1, "Torre A", "Rua , 100")
    torre_b = Torre(2, "Torre B", "Rua A, 200")
    
    fila = FilaDeEspera()
    id_counter = 1

    while True:
        print("\n1. Cadastrar Apartamento na Fila")
        print("2. Liberar Vaga")
        print("3. Imprimir Fila")
        print("0. Sair")
        
        opcao = input("Opção: ")

        if opcao == '1':
            num = input("Número do Apartamento: ")
            op_torre = input("Torre [1] A | [2] B: ")
            torre_escolhida = torre_a if op_torre == '1' else torre_b
            
            novo_apt = Apartamento(id_counter, num, torre_escolhida)
            fila.adicionar(novo_apt)
            id_counter += 1

        elif opcao == '2':
            try:
                vaga = int(input("Número da vaga liberada: "))
                fila.retirar(vaga)
            except ValueError:
                print("Digite um número válido.")

        elif opcao == '3':
            fila.imprimir()

        elif opcao == '0':
            break
        
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()