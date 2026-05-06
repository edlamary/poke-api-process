# FROM define como será a imagem base
FROM python:3.13-slim
# WORKDIR é trabalge dentro dessa pasta, /app é uma convenção
WORKDIR /app
# Copia o arquivo de dependências para dentro do container, o "." no final significa pasta atual, que é /app definida anteriormente
COPY requirements.txt .
# Instala as dependências, --no-cache-dir evita guardar arquivos desnecessários dentro do container, deixando a imagem mais leve
RUN pip install --no-cache-dir -r requirements.txt
# Copia o script principal (main) para dentro do container
COPY main.py .
# Define o comando que o Docker vai executar quando o container iniciar
CMD ["python", "main.py"]