## Sistema de Notícias Distribuído com gRPC (Publish/Subscribe)

Este projeto implementa um **sistema distribuído** utilizando **gRPC em Python**, no paradigma **Publish/Subscribe**.  
A aplicação simula um noticiário universitário onde:

- **Servidor**: mantém todas as notícias em memória e gerencia os assinantes.  
- **Publisher**: publica novas notícias pelo terminal.  
- **Clientes**: ao assinarem, recebem imediatamente as **3 últimas notícias** e continuam recebendo em tempo real todas as novas publicações.  

Toda a comunicação é feita via **gRPC**, e o ambiente distribuído é simulado com **Docker Compose**, onde cada container representa uma "máquina" na rede.

---

## Requisitos

- [Docker](https://docs.docker.com/get-docker/)  
- [Docker Compose](https://docs.docker.com/compose/install/)  

### Verifique se estão instalados:

```bash
docker --version
docker compose version
```

## Estrutura do projeto

```text
noticias/
├─ proto/
│  └─ noticias.proto        # Definição dos serviços e mensagens gRPC
├─ server.py                # Servidor gRPC (mantém notícias e repassa a assinantes)
├─ publisher.py             # Publicador interativo (inserir notícias pelo terminal)
├─ client.py                # Cliente assinante (recebe últimas 3 + em tempo real)
├─ requirements.txt         # Dependências Python
├─ Dockerfile               # Imagem base Python + gRPC
└─ docker-compose.yml       # Orquestração do cluster (5 máquinas)
```

## Executando o projeto

```bash
docker compose build
```

Abra 5 terminais (um para cada container/máquina):

### Terminal 1 – Servidor

```bash
docker compose up servidor
O servidor ficará escutando na porta 50051.
```

### Terminal 2 – Publisher (interativo)

```bash
docker compose run --rm -it publisher
```

Digite as notícias no formato:

Título: Aula suspensa
Conteúdo: Segunda-feira não haverá aula
Autor: Direção

### Terminais 3, 4 e 5 – Clientes

Em cada terminal, rode:

```bash
docker compose run --rm -it cliente1
docker compose run --rm -it cliente2
docker compose run --rm -it cliente3
```

Cada cliente receberá:

- As 3 últimas notícias já publicadas.
- Todas as novas notícias em tempo real.
