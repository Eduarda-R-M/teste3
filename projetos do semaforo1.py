import time
import random
import streamlit

#import streamlit as st
nomes = []
senhas = []
semaforos = ["machado_assis", "tiradentes", "barão_de_rio_branco", "dom_pedro_ii"]

while True:
    login = input("\nDigite o nome de usuário: ")
    pin = input("Digite a senha: ")
    if login in nomes and pin == senhas[nomes.index(login)]:
        print(f"\nLogin realizado com sucesso! Olá, {login}.")
        break
    else:
        print("Usuário não encontrado ou senha incorreta.")
        decisao = input("Deseja criar uma conta? (s/n): ").lower()
        if decisao == "s":
            novo_nome = input("Escolha um nome de usuário: ")
            novo_pin = input("Escolha uma senha: ")
            nomes.append(novo_nome)
            senhas.append(novo_pin)
            print("Conta criada! Agora faça o login.")
        else:
            decisao = input("Quer sair do sistema? (s/n): ").lower()
            if decisao == "s":
                print("Encerrando sistema...")
                exit()

semaforo_trafego = ["alto", "médio", "baixo"]
semaforo_estado = ["verde", "amarelo", "vermelho"]
semaforos_ativos = [
    {"nome": "machado_de_assis", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "tiradentes", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "barão_de_rio_branco", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "dom_pedro_||", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "manuel_dias_ruivo", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "liberdade", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "itaici", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "itachi", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "amaro_domingos_andrade", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "duque_de_fonseca", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "mondstadt", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "são_jose", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "liyhue", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "são_paulo", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "jardim_italia", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "jardim_das_sombras_quimeras", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "buque_de_noiva", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "jardim_santa_branca", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "avenida_anhanguera", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "jardim_santa_angela", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "avenida_krupp", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "filhos_da_inconfidencia", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "avenida_jundiaí", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "r.Tze", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "avenida_sem_fim", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "don_quixote", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "coloca_tente", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "Sem_nada", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "fortaleza_dos_anoes", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
    {"nome": "avenida_kazuha", "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)},
]
semaforos_deligados = [{"nome": "theodoro_sampaio", "estado": "desligado", "trafego": "baixo"}]

class SemaforoInteligente:
    def __init__(self):
        self.estado = "VERMELHO"

    def atualizar_sinal(self, fluxo_veiculos):
       
        if fluxo_veiculos == "ALTO":
            tempo_verde = 15  
        else:
            tempo_verde = 5  

        print(f"--- SEMÁFORO: VERDE por {tempo_verde} segundos ---")
        time.sleep(tempo_verde)

        print("--- SEMÁFORO: AMARELO por 3 segundos ---")
        time.sleep(3)

        self.estado = "VERMELHO"
        print("--- SEMÁFORO: VERMELHO ---")
        time.sleep(5) 

while True:
    print("1 - Configurações de semaforos")
    print("2 - ver estado do semaforos")
    print("3 -relatório de tráfego")
    print("4 - Sair")
    opcao = input("Digite uma opção: ")

    if opcao == "1":
        print("Configurações de semáforos")
        for semaforo in semaforos_ativos:
            print(f"{semaforo['nome']} - {semaforo['estado']} - Tráfego: {semaforo['trafego']}")
            print("1 - alterar estado do semaforo")
            print("2 - desligar semaforo")
            print("3 - ligar semaforo")
            print("4 - adicionar semaforo")
            print("5 - voltar ao menu principal")
            decisão = input("Digite uma opção: ")
            if decisão == "1":
                semaforo_alterar = input("Digite o nome do semaforo a ser alterado: ")
                for semaforo in semaforos_ativos:
                    if semaforo["nome"] == semaforo_alterar:
                        novo_estado = input("Digite o novo estado (verde/amarelo/vermelho): ").lower()
                        if novo_estado in semaforo_estado:
                            semaforo["estado"] = novo_estado
                            print(f"Semaforo {semaforo_alterar} atualizado para {novo_estado}.")
                        else:
                            print("Estado inválido.")
                        break
                else:
                    print("Semaforo não encontrado.")
            elif decisão == "2":
                semaforo_desligado = input("Digite o nome do semaforo a ser desligado: ")
                for semaforo in semaforos_ativos:
                    if semaforo["nome"] == semaforo_desligado:
                        semaforos_deligados.append(semaforo)
                        semaforos_ativos.remove(semaforo)
                        print(f"Semaforo {semaforo_desligado} desligado.")
                        break
                else:
                    print("Semaforo não encontrado.")
            elif decisão == "3":
                semaforo_ligado = input("Digite o nome do semaforo a ser ligado: ")
                for semaforo in semaforos_deligados:
                    if semaforo["nome"] == semaforo_ligado:
                        semaforos_ativos.append(semaforo)
                        semaforos_deligados.remove(semaforo)
                        print(f"Semaforo {semaforo_ligado} ligado.")
                        break
                else:
                    print("Semaforo não encontrado.")
            elif decisão == "4":
                novo_semaforo = input("Digite o nome do novo semaforo: ")
                semaforos_ativos.append({"nome": novo_semaforo, "estado": random.choice(semaforo_estado), "trafego": random.choice(semaforo_trafego)})
                print(f"Semaforo {novo_semaforo} adicionado como ativo.")
            elif decisão == "5":     
                print("Voltando ao menu principal...")
                break   
            else:
                print("Opção inválida.")
        continue
    elif opcao == "2":
        for semaforo in semaforos_ativos:
            estado = random.choice(semaforo_estado)
            print(f"Semáforo {semaforo['nome']} está {estado.upper()} - Tráfego: {semaforo['trafego']}")
        continue
    elif opcao == "3":
        print("Relatório de tráfego:")
        for semaforo in semaforos_ativos:
            print(f"{semaforo['nome']} - Tráfego: {semaforo['trafego']}")
        
        semaforo_int = SemaforoInteligente()
    
        trafego = semaforo['trafego']
        if trafego.lower() in ("alto", "muito alto"):
            nivel = "ALTO"
        else:
            nivel = "BAIXO"
        print(f"Monitoramento detectando tráfego {nivel}:")
        semaforo_int.atualizar_sinal(nivel)
        continue
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválido. Tente novamente.")
        continue    
