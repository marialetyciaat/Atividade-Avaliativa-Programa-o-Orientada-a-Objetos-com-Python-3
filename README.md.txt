# FastDelivery Express - Sistema de Gerenciamento de Entregas

Este projeto consiste em um sistema completo de gerenciamento de entregas urbanas desenvolvido em **Python 3**. O sistema foi projetado utilizando os conceitos mais avançados de **Programação Orientada a Objetos (POO)** e boas práticas adotadas no mercado de trabalho, com uma arquitetura organizada em pacotes e separação de responsabilidades.

O software funciona totalmente via terminal (console) e permite o controle de clientes, entregadores, criação de pedidos e cálculo automatizado de frete com base em diferentes regras de negócio.

---

## Tecnologias Utilizadas

* **Python 3.10+**: Linguagem de programação principal utilizada.
* **Git**: Ferramenta de versionamento de código.
* **GitHub**: Plataforma de hospedagem do repositório público e controle de commits.

---

## Estrutura de Pastas e Pacotes

A arquitetura do projeto foi rigorosamente dividida para garantir que cada arquivo cuide apenas de uma função específica no sistema (Separação de Responsabilidades):

```text
fast_delivery/
│
├── main.py                          # Ponto de entrada do sistema (Maestro central)
├── README.md                        # Documentação técnica do projeto
│
├── modelos/                         # Contém as entidades de dados (Classes de POO)
│   ├── pessoa.py                    # Classe base (Superclasse) com dados comuns
│   ├── cliente.py                   # Entidade Cliente (Herda de Pessoa)
│   ├── entregador.py                # Entidade Entregador (Herda de Pessoa)
│   ├── pedido.py                    # Agregador que junta Cliente, Entrega e Status
│   └── entrega.py                   # Regras de cálculo de frete (Comum, Expressa, Premium)
│
├── interfaces/                      # Contém os contratos e regras abstratas
│   └── calculo_frete_interface.py   # Interface que dita como o frete deve ser calculado
│
├── services/                        # Camada de persistência e lógica de negócio
│   ├── cliente_service.py           # Gerencia a lista de clientes em memória
│   ├── entrega_service.py           # Fábrica para instanciar o tipo correto de entrega
│   └── pedido_service.py            # Gerencia as ações e ciclo de vida dos pedidos
│
└── util/                            # Funções utilitárias e suporte ao sistema
    ├── validador.py                 # Validações de segurança (CPF, Números positivos)
    ├── formatador.py                # Formataçõesvisuais (Moeda R$, Máscara de CPF)
    └── menu.py                      # Desenha a interface visual do terminal