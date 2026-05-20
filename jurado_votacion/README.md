# Jurado de Votación – Colegio Elías Puyana

Sistema de registro de votos para jornada electoral escolar.

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecutar

```bash
python app.py
```

Abrir en el navegador: http://localhost:5000

## Usuarios de prueba

| Usuario  | Contraseña | Rol          |
|----------|------------|--------------|
| jurado01 | 1234       | Mesa 1       |
| jurado02 | 1234       | Mesa 2       |
| jurado03 | 1234       | Mesa 3       |
| admin    | admin123   | Administrador|

## Páginas

- `/`            → Inicio de sesión
- `/dashboard`   → Panel del jurado (registrar votos)
- `/resultados`  → Ver resultados consolidados
- `/logout`      → Cerrar sesión

## Notas

Los votos se almacenan en memoria (se reinician al reiniciar el servidor).
Para persistencia, conectar una base de datos SQLite con SQLAlchemy.
