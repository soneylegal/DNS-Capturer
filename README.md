# DNS Monitor ![Python](https://img.shields.io/badge/python-3.13.5-blue) ![Electron](https://img.shields.io/badge/electron-v37.2.5-green) ![License](https://img.shields.io/badge/license-MIT-lightgrey)


Um monitor de tráfego DNS feito com **Electron** + **Python** + **SQLite**, capaz de capturar e exibir, em tempo real, os domínios acessados por um computador. Ideal para uso educacional, testes de rede e introdução a conceitos de sniffing, bancos de dados e integração entre linguagens.

---

## Motivação

Nem sempre conseguimos ver com clareza o que um computador acessa “por trás dos panos”. Este projeto foi criado como um exercício de **observação do tráfego DNS**, oferecendo uma interface gráfica simples que exibe os domínios consultados via **requisições UDP porta 53**, capturados com `scapy` e enviados para o Electron em tempo real.

Muitos malwares utilizam comunicação por DNS para **evitar detecção** e se manterem ocultos. Monitorar os domínios acessados pode ajudar a identificar chamadas suspeitas para servidores remotos incomuns.

---

## Tecnologias usadas

- **Electron** – Interface gráfica e empacotamento.
- **Python** – Captura de pacotes DNS com Scapy.
- **SQLite** – Armazenamento dos domínios capturados.
- **IPC (Inter Process Communication)** – Comunicação entre Python e Electron.

---

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/soneylegal/dns-monitor.git
cd dns-monitor
```

### 2. Instale as dependências do Electron

```bash
npm install electron --save-dev
```

### 3. Instale os requisitos Python

Você precisará do Python e do `pip`.

```bash
pip install scapy
```

---

## Como usar

1. Primeiro rode o código de depuração em `sniffer.py` para mostrar as interfaces.

2. No arquivo `sniffer.py`, configure a variável `interface_to_use` com o nome da interface.
 (essa parte é tentativa e erro, uma interface pode rodar, a outra não - geralmente a segunda funciona).

Execute o app com:

```bash
npm start
```

A interface será exibida mostrando os domínios capturados em tempo real. O banco de dados `db.sqlite` será criado automaticamente e armazenará os registros na pasta `backend/`.

---

## Ética e uso responsável

Este programa **não quebra criptografia** e **não intercepta conteúdo** HTTPS. Ele apenas escuta pacotes DNS, que são geralmente **não criptografados**. 

**Use apenas em ambientes de teste ou com autorização.**  
Monitorar dispositivos de terceiros sem consentimento pode ser ilegal.

---

## Futuro do projeto

O próximo passo será transformar este projeto em um **proxy HTTPS local**, capaz de:

- Interceptar tráfego HTTPS via `mitmproxy`
- Salvar URLs completas, métodos e payloads
- Visualizar os dados em tempo real na interface

---

## Autor

Davi (soneylegal) (https://github.com/soneylegal)