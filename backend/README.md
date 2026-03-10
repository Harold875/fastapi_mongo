# Ejecucion del proyecto

Para iniciar el proyecto se utiliza los siguiente comando:

Se utiliza el gestor de paquetes de `uv`, mas informacion de uv en el siguiente link: https://docs.astral.sh/uv/getting-started/installation/

```bash
cd backend/
```

Desde el directorio `./backend/` se puede instalar las dependencias con `uv sync`

```bash
uv sync
```

Y luego se ejecuta el servido con el siguiente comando:

```py
uv run uvicorn main:app
```

## Base de datos

**Importante**

La API REST utiliza MongoDB para la base de datos asi que se necesita tener una base de datos MongoDB ejecutandose antes de inciar el servidor.

Puede crear un base de datos de mongo, se puede utilizar Docker con el siguiente comando:

```bash
docker run -d --rm -p 27017:27017 --name mongodb mongo:latest
```


## Extra

Para iniciar el servidor en modo desarrollo se utiliza este comando:

```py
uv run uvicorn main:app --reload
```