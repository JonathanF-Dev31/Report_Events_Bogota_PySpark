FROM bitnami/spark:3.5.0

USER root
WORKDIR /workspace

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN pip install --no-cache-dir py4j

RUN apt-get update && apt-get install -y ncurses-bin

COPY . .

