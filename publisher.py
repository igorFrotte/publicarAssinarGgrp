import grpc
import noticias_pb2
import noticias_pb2_grpc

def run():
    channel = grpc.insecure_channel("servidor:50051")
    stub = noticias_pb2_grpc.NoticiasServiceStub(channel)

    print("=== Publisher de Notícias ===")
    print("Digite 'sair' no título para encerrar.\n")

    while True:
        titulo = input("Título: ")
        if titulo.lower() == "sair":
            break
        conteudo = input("Conteúdo: ")
        autor = input("Autor: ")

        resposta = stub.PublicarNoticia(
            noticias_pb2.Noticia(titulo=titulo, conteudo=conteudo, autor=autor)
        )
        print("Servidor respondeu:", resposta.mensagem)
        print("-" * 40)

if __name__ == "__main__":
    run()
