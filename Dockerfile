FROM python:3.12

WORKDIR /app

# copia requisitos e instala
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copia código e proto
COPY . /app

# gera stubs gRPC a partir do proto
RUN python -m grpc_tools.protoc -I=proto --python_out=. --grpc_python_out=. proto/noticias.proto

# comando default (será sobrescrito pelo docker-compose conforme serviço)
CMD ["python", "server.py"]
