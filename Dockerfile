# Imagen base con Python
FROM python:3.13-slim

# Crear directorio de trabajo en el contenedor
WORKDIR /app

# Copiar dependencias e instalarlas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo el código al contenedor
COPY . .

# Exponer puerto (Azure App Service asignará uno en $PORT)
EXPOSE 8000

# Comando de inicio de la app
CMD ["python", "convertFile.py"]
