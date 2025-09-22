import grpc
import noticias_pb2
import noticias_pb2_grpc

def run(nome):
    channel = grpc.insecure_channel("servidor:50051")
    stub = noticias_pb2_grpc.NoticiasServiceStub(channel)

    print(f"[{nome}] Assinando servidor de notícias...")
    for noticia in stub.Assinar(noticias_pb2.AssinaturaRequest(nome_cliente=nome)):
        print(f"\n[{nome}] Nova notícia recebida:")
        print(f"  📌 {noticia.titulo}")
        print(f"  📝 {noticia.conteudo}")
        print(f"  ✍  {noticia.autor}")

if __name__ == "__main__":
    import sys
    nome = sys.argv[1] if len(sys.argv) > 1 else "Cliente"
    run(nome)
