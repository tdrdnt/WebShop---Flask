# Folosim o imagine oficiala Python slim
FROM python:3.11-slim

# Setam directorul de lucru in container
WORKDIR /server

# Copiem fișierele necesare in container
COPY requirements.txt requirements.txt
COPY . .

# Instalam dependentele din requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
RUN chmod 666 /var/run/docker.sock


# Expunem portul pe care Flask-ul ruleaza (default 5000)
EXPOSE 5000

# Variabila de mediu ca sa pornim Flask-ul corect
ENV FLASK_APP=server.py
ENV FLASK_RUN_HOST=0.0.0.0

# Comanda care porneste serverul Flask
CMD ["flask", "run"]
