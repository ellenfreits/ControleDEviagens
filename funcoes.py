def RegistrarViagens(ListaViagens):
    motorista = input("Quem é o motorista?")
    destino = input("Qual é o destino?")
    distancia = input("Qual a distancia?")
    combustivel = input("Qual a quantidade de combustível?")
    viagem = {
        "motorista": motorista,
        "destino": destino,
        "distancia": distancia,
        "combustivel": combustivel
    }
    ListaViagens.append(viagem)

def ExibirViagens(ListaViagens):
    print(ListaViagens)

def BuscarMotorista(ListaViagens,motorista):
    motorista = input("Quem é o motorista?")
    resultado = []
    for i in ListaViagens:
        if i["motorista"] == motorista:
            resultado.append(i)
    return resultado

