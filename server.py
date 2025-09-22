import grpc
from concurrent import futures
import noticias_pb2
import noticias_pb2_grpc
import time

class NoticiasServiceServicer(noticias_pb2_grpc.NoticiasServiceServicer):
    def __init__(self):
        self.assinantes = []  # lista de filas (uma por cliente)
        self.noticias = []    # todas as notícias publicadas

    def PublicarNoticia(self, request, context):
        noticia = noticias_pb2.Noticia(
            titulo=request.titulo,
            conteudo=request.conteudo,
            autor=request.autor
        )

        # armazena todas
        self.noticias.append(noticia)

        # envia a todos os assinantes
        for fila in self.assinantes:
            fila.append(noticia)

        return noticias_pb2.Resposta(mensagem="Notícia publicada com sucesso!")

    def Assinar(self, request, context):
        fila = []
        self.assinantes.append(fila)

        # envia as últimas 3 no ato da assinatura
        for n in self.noticias[-3:]:
            yield n

        # envia notícias futuras em tempo real
        while True:
            if fila:
                yield fila.pop(0)
            time.sleep(0.2)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    noticias_pb2_grpc.add_NoticiasServiceServicer_to_server(
        NoticiasServiceServicer(), server
    )
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Servidor rodando em :50051")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
