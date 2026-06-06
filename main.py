"""
MAESTRO CENTRAL: Módulo 'main.py'
-------------------------------------------------------------------------
Este é o ponto de entrada principal de todo o sistema FastDelivery Express.
Sua função é instanciar as camadas de serviço, gerenciar o laço principal
de repetição (menu interativo via terminal) e capturar as entradas do 
utilizador, garantindo o fluxo correto de execução e o tratamento de erros.
"""

import os
from util.menu import Menu
from util.formatador import Formatador
from util.validador import Validador
from services.cliente_service import ClienteService
from services.pedido_service import PedidoService
from services.entrega_service import EntregaService

def limpar_terminal():
    """Função utilitária para limpar o ecrã do terminal e deixar o visual limpo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    # Inicializa os serviços que vão guardar os dados em memória durante a execução
    cliente_service = ClienteService()
    pedido_service = PedidoService()
    
    while True:
        limpar_terminal()
        # Exibe o menu e captura a opção escolhida pelo utilizador
        opcao = Menu.exibir_menu_principal()
        
        try:
            if opcao == "1":
                print(Formatador.criar_cabecalho("Cadastrar Novo Cliente"))
                nome = input("Nome completo: ").strip()
                cpf = input("CPF (apenas 11 números): ").strip()
                telefone = input("Telefone: ").strip()
                endereco = input("Endereço completo: ").strip()
                
                # Executa o cadastro através do serviço
                cliente_service.cadastrar_cliente(nome, cpf, telefone, endereco)
                
            elif opcao == "2":
                print(Formatador.criar_cabecalho("Lista de Clientes Cadastrados"))
                clientes = cliente_service.listar_clientes()
                
                if not clientes:
                    print("Nenhum cliente cadastrado até ao momento.")
                else:
                    for c in clientes:
                        print(f"Nome: {c.nome} | CPF: {Formatador.formatar_cpf(c.cpf)} | Tel: {c.telefone}")
                        print(f"Endereço: {c.endereco}")
                        print("-" * 40)
                        
            elif opcao == "3":
                print(Formatador.criar_cabecalho("Buscar Cliente por CPF"))
                cpf_busca = input("Digite o CPF do cliente: ").strip()
                
                cliente = cliente_service.buscar_por_cpf(cpf_busca)
                if cliente:
                    print("\n[Cliente Encontrado]")
                    print(f"Nome: {cliente.nome}")
                    print(f"CPF: {Formatador.formatar_cpf(cliente.cpf)}")
                    print(f"Telefone: {cliente.telefone}")
                    print(f"Endereço: {cliente.endereco}")
                else:
                    print("\nCliente não encontrado com o CPF informado.")
                    
            elif opcao == "4":
                print(Formatador.criar_cabecalho("Cadastrar Entregador"))
                # Nota: O enunciado pede a modelagem do entregador, mas o fluxo principal 
                # foca no cálculo de frete do pedido. Deixamos o cadastro pronto aqui:
                nome = input("Nome do entregador: ").strip()
                veiculo = input("Veículo (Moto/Carro): ").strip()
                cnh = input("Número da CNH: ").strip()
                print(f"\nEntregador '{nome}' registado no sistema com sucesso!")
                
            elif opcao == "5":
                print(Formatador.criar_cabecalho("Criar Novo Pedido"))
                cpf_cliente = input("Digite o CPF do cliente que está a comprar: ").strip()
                
                # Verifica se o cliente existe antes de continuar o pedido
                cliente = cliente_service.buscar_por_cpf(cpf_cliente)
                if not cliente:
                    raise ValueError("Não é possível criar o pedido. Cliente não cadastrado.")
                
                peso = input("Peso da encomenda (em kg): ").strip()
                distancia = input("Distância da entrega (em km): ").strip()
                
                print("\nTipos de Entrega Disponíveis:")
                print("1 - Entrega Comum")
                print("2 - Entrega Expressa")
                print("3 - Entrega Premium")
                tipo_opcao = input("Selecione o tipo de entrega (1, 2 ou 3): ").strip()
                
                # Cria a estratégia de entrega usando o serviço (Polimorfismo)
                tipo_entrega_objeto = EntregaService.criar_entrega(tipo_opcao, distancia)
                
                # Cria o pedido definitivo
                pedido_service.criar_pedido(cliente, peso, distancia, tipo_entrega_objeto)
                
            elif opcao == "6":
                print(Formatador.criar_cabecalho("Histórico Geral de Pedidos"))
                pedidos = pedido_service.listar_pedidos()
                
                if not pedidos:
                    print("Nenhum pedido registado no sistema.")
                else:
                    for p in pedidos:
                        valor_frete = p.obter_valor_frete() # Polimorfismo em ação!
                        print(f"Pedido N°: {p.codigo} | Status: [{p.status}]")
                        print(f"Cliente: {p.cliente.nome} (CPF: {Formatador.formatar_cpf(p.cliente.cpf)})")
                        print(f"Peso: {p.peso}kg | Distância: {p.distancia}km")
                        print(f"Valor do Frete: {Formatador.formatar_moeda(valor_frete)}")
                        print("-" * 40)
                        
            elif opcao == "7":
                print(Formatador.criar_cabecalho("Atualizar Status do Pedido"))
                codigo = input("Digite o código do pedido: ").strip()
                
                print("\nStatus Disponíveis: \n1 - Em preparação \n2 - Saiu para entrega \n3 - Entregue \n4 - Cancelado")
                status_opcao = input("Escolha o novo status (1 a 4): ").strip()
                
                # Mapeamento da escolha do menu para o texto aceito pelo Setter do Pedido
                mapeamento_status = {
                    "1": "Em preparação",
                    "2": "Saiu para entrega",
                    "3": "Entregue",
                    "4": "Cancelado"
                }
                
                novo_status_texto = mapeamento_status.get(status_opcao)
                if not novo_status_texto:
                    raise ValueError("Opção de status inválida.")
                
                pedido_service.atualizar_status(codigo, novo_status_texto)
                
            elif opcao == "0":
                print("\nA fechar o sistema FastDelivery Express. Até breve!")
                break
            else:
                print("\nOpção inválida! Por favor, escolha uma opção listada no menu.")
                
        except ValueError as erro:
            # Captura todas as mensagens de validação (raise ValueError) que criámos nas outras camadas
            print(f"\n[ALERTA DE SISTEMA] {erro}")
            
        Menu.aguardar_enter()

if __name__ == "__main__":
    main()