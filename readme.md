# Sistema de Gestión de Transporte

## Evaluación N.° 4 - Programación Backend: autenticación, autorización y documentación API

Sistema web desarrollado con Django y Django REST Framework para centralizar y digitalizar los procesos administrativos de una empresa de transporte.

La aplicación permite gestionar usuarios, conductores, vehículos, rutas, viajes, historial de cambios de estado e incidencias mediante una interfaz web y una API REST.

La tercera evaluación incorporó un CRUD web completo mediante vistas basadas en clases (CBV), formularios personalizados, autenticación de usuarios y navegación entre las diferentes secciones del sistema, manteniendo las funcionalidades desarrolladas en las evaluaciones anteriores. La actualización actual incorpora autorización por grupos y permisos, interfaces adaptadas al usuario y documentación OpenAPI mediante Swagger y ReDoc.

---

## 1. Tecnologías utilizadas

- Python.
- Django.
- Django REST Framework.
- drf-spectacular.
- drf-spectacular-sidecar.
- MySQL 8.
- WampServer.
- PyMySQL.
- Python-decouple.
- HTML5.
- CSS3.
- Bootstrap 5.3.2.
- Git y GitHub.
- Visual Studio Code.

---

## 2. Modelo de datos

El sistema cuenta con siete entidades relacionadas entre sí.

| Entidad | Descripción |
|---|---|
| Usuario | Usuario personalizado con roles de administrador, operador y conductor. |
| Conductor | Información personal del conductor, identificación y licencia. |
| Vehiculo | Registro de patente, marca, modelo, capacidad y estado operativo. |
| Ruta | Origen, destino, distancia y duración estimada del recorrido. |
| Viaje | Asociación entre una ruta, un vehículo y un conductor. |
| HistorialEstadoViaje | Registro de cambios de estado de los viajes. |
| Incidencia | Registro de acontecimientos excepcionales asociados a los viajes. |

La entidad Viaje constituye uno de los elementos centrales del sistema, debido a que relaciona los recursos necesarios para realizar una operación de transporte.

---

## 3. Instalación y configuración

### 3.1. Clonar el repositorio

```bash
git clone https://github.com/ShihoO21/Evaluacion-1-BACKEND.git
cd Evaluacion-1-BACKEND
```

### 3.2. Crear el entorno virtual

```powershell
python -m venv GestionTransporte
```

Activar el entorno virtual desde PowerShell:

```powershell
.\GestionTransporte\Scripts\Activate.ps1
```

En caso de que PowerShell bloquee la ejecución:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Posteriormente, ejecutar nuevamente el comando de activación.

### 3.3. Instalar las dependencias

```powershell
python -m pip install -r requirements.txt
```

### 3.4. Configurar MySQL

1. Abrir WampServer.
2. Iniciar los servicios.
3. Comprobar que MySQL se encuentre en ejecución.
4. Acceder a phpMyAdmin con una cuenta que tenga permisos administrativos.
5. Ejecutar el contenido del siguiente archivo:

```text
sql/bdgestion.sql
```

El script SQL contiene las instrucciones necesarias para:

- Crear la base de datos transporte_db.
- Crear el usuario específico de la aplicación.
- Asignar los permisos correspondientes sobre la base de datos.
- Actualizar los privilegios.

El script también se entrega mediante la plataforma de evaluación con el nombre bdgestion.pdf, de acuerdo con las instrucciones de entrega.

Para ejecutar dicha copia, se debe recuperar su extensión original .sql.

### 3.5. Configurar las variables de entorno

Por motivos de seguridad y de acuerdo con las instrucciones de la evaluación, el archivo .env no se encuentra incluido en el repositorio de GitHub.

Este archivo se entrega por separado mediante la plataforma de evaluación con el nombre:

```text
.env.pdf
```

Para configurar la aplicación:

1. Descargar el archivo .env.pdf entregado mediante la plataforma.
2. Eliminar únicamente la extensión .pdf, dejando el nombre .env.
3. Ubicar el archivo en la carpeta principal del proyecto, junto a manage.py.
4. Comprobar que las variables coincidan con la configuración de MySQL.

Como alternativa en una instalación nueva, copiar `.env.example` a `.env` y completar la clave secreta y las credenciales locales de MySQL. La plantilla pública no contiene las claves originales.

El archivo contiene las siguientes variables:

| Variable | Descripción |
|---|---|
| DB_NAME | Nombre de la base de datos. |
| DB_USER | Usuario de MySQL. |
| DB_PASSWORD | Contraseña del usuario de MySQL. |
| DB_HOST | Dirección del servidor de base de datos. |
| DB_PORT | Puerto de conexión. |
| SECRET_KEY | Clave secreta de Django. |
| DEBUG | Configuración del modo de depuración. |

Las variables se obtienen mediante la librería python-decouple, evitando escribir directamente las credenciales en settings.py.

El archivo .env se encuentra excluido del seguimiento de Git mediante .gitignore.

Las credenciales de desarrollo están destinadas exclusivamente al entorno académico local y no deben utilizarse en producción.

### 3.6. Aplicar las migraciones

Una vez configurada la conexión con MySQL, ejecutar:

```powershell
python manage.py migrate
```

Este comando crea las tablas necesarias para el funcionamiento de la aplicación.

### 3.7. Crear un superusuario

Para acceder al sistema de gestión, se debe crear un superusuario de Django mediante el siguiente comando:

```powershell
python manage.py createsuperuser
```

El sistema solicitará:

- Nombre de usuario.
- Correo electrónico.
- Contraseña.
- Confirmación de contraseña.

Las credenciales son definidas por la persona que realiza la instalación.

El superusuario permite acceder al sistema de gestión y al panel administrativo de Django.

Para reproducir las pruebas de autorización en una instalación nueva:

1. Iniciar el servidor y acceder a `/admin/` con el superusuario.
2. En Groups, crear el grupo `Consultores` y asignarle los permisos `view` de las siete entidades de Transporte.
3. Crear el grupo `Operadores`. Asignar los permisos `view` de las siete entidades, más `add` y `change` de conductores, vehículos, rutas, viajes, historial de estado de viajes e incidencias. No asignar permisos `delete` ni permisos de creación o modificación de usuarios.
4. En Users, crear las cuentas de prueba `consultor` y `operador`, definiendo contraseñas locales propias. Asignar cada cuenta a su grupo correspondiente y mantenerlas sin privilegios de superusuario ni de personal administrativo (`is_staff`).
5. Iniciar sesión en `/login/` con cada cuenta para comprobar los permisos. No asignar el rol ADMIN a las cuentas restringidas.

Los permisos se comprueban en el servidor; las etiquetas de los grupos facilitan su gestión.

Los usuarios registrados en una base de datos local no se transfieren automáticamente al clonar el repositorio.

### 3.8. Cargar datos de prueba

De manera opcional, se pueden generar registros ficticios mediante el siguiente comando:

```powershell
python manage.py poblar_datos
```

Para indicar una cantidad personalizada:

```powershell
python manage.py poblar_datos --cantidad 100
```

El comando también dispone de la opción --limpiar.

Esta opción elimina registros existentes y debe utilizarse exclusivamente en una base de datos de prueba.

### 3.9. Comprobar el proyecto

```powershell
python manage.py check
```

Este comando permite comprobar la configuración general del proyecto.

### 3.10. Iniciar el servidor

```powershell
python manage.py runserver
```

La aplicación estará disponible en:

http://127.0.0.1:8000/

WampServer debe mantenerse en ejecución durante el funcionamiento de la aplicación.

---

## 4. Acceso al sistema

| Sección | URL |
|---|---|
| Página de bienvenida | http://127.0.0.1:8000/ |
| Inicio de sesión | http://127.0.0.1:8000/login/ |
| Sistema de gestión | http://127.0.0.1:8000/transporte/gestion/vehiculos/ |
| API REST | http://127.0.0.1:8000/transporte/ |
| Administración Django | http://127.0.0.1:8000/admin/ |
| ReDoc | http://127.0.0.1:8000/api/redoc/ |
| Swagger | http://127.0.0.1:8000/api/swagger/ |
| Esquema OpenAPI | http://127.0.0.1:8000/api/schema/ |

La página de bienvenida es de acceso público.

Para utilizar las funcionalidades administrativas del sistema se requiere una cuenta autorizada.

### 4.1. Inicio de sesión

Para ingresar al sistema, se deben utilizar las credenciales de una cuenta autorizada, creada durante la instalación o desde el panel administrativo.

Por seguridad, las credenciales no se muestran en el formulario de inicio de sesión ni se incluyen en este documento.

---

## 5. CRUD mediante vistas basadas en clases (CBV)

Durante la tercera evaluación se incorporaron las vistas genéricas nativas de Django para realizar las operaciones CRUD desde una interfaz web.

| Vista | Funcionalidad |
|---|---|
| ListView | Visualización del listado de registros. |
| DetailView | Consulta individual de un registro. |
| CreateView | Creación de nuevos registros. |
| UpdateView | Modificación de registros existentes. |
| DeleteView | Eliminación de registros con confirmación previa. |

Cada una de las siete entidades dispone de las cinco operaciones, obteniendo un total de 35 vistas CRUD.

### 5.1. Vistas implementadas

| Entidad | ListView | DetailView | CreateView | UpdateView | DeleteView |
|---|---|---|---|---|---|
| Usuario | Sí | Sí | Sí | Sí | Sí |
| Conductor | Sí | Sí | Sí | Sí | Sí |
| Vehiculo | Sí | Sí | Sí | Sí | Sí |
| Ruta | Sí | Sí | Sí | Sí | Sí |
| Viaje | Sí | Sí | Sí | Sí | Sí |
| HistorialEstadoViaje | Sí | Sí | Sí | Sí | Sí |
| Incidencia | Sí | Sí | Sí | Sí | Sí |

### 5.2. Reutilización de código

Para evitar la duplicación de código se implementaron clases base reutilizables:

- CRUDMixin.
- ListaBase.
- DetalleBase.
- CrearBase.
- EditarBase.
- EliminarBase.

Estas clases permiten centralizar el comportamiento de las vistas, la generación de enlaces, los mensajes de confirmación y el control de acceso.

Cada entidad dispone de su propia configuración y utiliza las clases correspondientes a las operaciones CRUD.

---

## 6. Rutas del CRUD web

Las rutas del sistema de gestión utilizan el prefijo:

```text
/transporte/gestion/
```

De esta manera se mantienen separadas de las rutas correspondientes a la API REST.

### 6.1. Listados por entidad

| Entidad | URL |
|---|---|
| Usuarios | /transporte/gestion/usuarios/ |
| Conductores | /transporte/gestion/conductores/ |
| Vehículos | /transporte/gestion/vehiculos/ |
| Rutas | /transporte/gestion/rutas/ |
| Viajes | /transporte/gestion/viajes/ |
| Historial de viajes | /transporte/gestion/historial/ |
| Incidencias | /transporte/gestion/incidencias/ |

### 6.2. Ejemplo de rutas para vehículos

| Operación | URL |
|---|---|
| Listar | /transporte/gestion/vehiculos/ |
| Crear | /transporte/gestion/vehiculos/crear/ |
| Visualizar | /transporte/gestion/vehiculos/1/ |
| Modificar | /transporte/gestion/vehiculos/1/editar/ |
| Eliminar | /transporte/gestion/vehiculos/1/eliminar/ |

El identificador numérico corresponde a la clave primaria del registro.

La misma estructura se utiliza para las demás entidades.

---

## 7. Formularios y widgets

Los formularios se encuentran centralizados en el archivo:

```text
transporte/forms.py
```

Se utilizan formularios basados en ModelForm y UserCreationForm, definiendo explícitamente los campos que se presentan al usuario.

### 7.1. Formularios implementados

- UsuarioForm.
- UsuarioUpdateForm.
- ConductorForm.
- VehiculoForm.
- RutaForm.
- ViajeForm.
- HistorialEstadoViajeForm.
- IncidenciaForm.

La creación y modificación de usuarios utilizan formularios separados para evitar cambios accidentales en sus contraseñas.

### 7.2. Widgets utilizados

| Widget | Funcionalidad |
|---|---|
| TextInput | Ingreso de información textual. |
| NumberInput | Ingreso de valores numéricos. |
| EmailInput | Ingreso de correo electrónico. |
| PasswordInput | Ingreso de contraseñas con caracteres ocultos. |
| DateInput | Selección de fechas. |
| DateTimeInput | Selección de fecha y hora. |
| Select | Selección de opciones disponibles. |
| Textarea | Ingreso de observaciones y descripciones. |
| CheckboxInput | Selección de valores booleanos. |

Los controles utilizan clases de Bootstrap y atributos HTML personalizados, tales como class, placeholder, rows, min y step.

### 7.3. Validaciones

El formulario de viajes incorpora validaciones adicionales:

- La fecha de llegada no puede ser anterior a la fecha de salida.
- La cantidad de pasajeros no puede superar la capacidad del vehículo seleccionado.

También se utilizan las validaciones correspondientes a los modelos y formularios de Django.

---

## 8. Interfaz de usuario y navegación

La interfaz web se encuentra desarrollada mediante HTML, CSS y Bootstrap.

Se utiliza un menú lateral que muestra los módulos según los permisos de visualización del usuario. El enlace al panel administrativo se muestra a usuarios con `is_staff`. Los botones de creación, edición y eliminación se muestran según los permisos efectivos de cada modelo.

Las operaciones disponibles incluyen:

- Listar registros.
- Consultar detalles.
- Crear registros.
- Editar información.
- Eliminar registros.
- Confirmar o cancelar operaciones.
- Iniciar y cerrar sesión.

El sistema incorpora mensajes de confirmación para informar cuando un registro ha sido creado, modificado o eliminado.

### 8.1. Plantillas HTML

| Archivo | Funcionalidad |
|---|---|
| bienvenida.html | Página pública principal. |
| 403.html | Página personalizada de acceso denegado. |
| crud/base.html | Diseño general y menú de navegación. |
| crud/lista.html | Listado de registros. |
| crud/detalle.html | Información individual de un registro. |
| crud/formulario.html | Creación y modificación de registros. |
| crud/confirmar_eliminar.html | Confirmación previa a la eliminación. |
| crud/login.html | Inicio de sesión. |

Las plantillas del CRUD se reutilizan entre las diferentes entidades del sistema.

Bootstrap se carga mediante CDN, por lo que se requiere conexión a Internet para visualizar todos sus estilos.

---

## 9. Autenticación y seguridad

El sistema incorpora autenticación mediante las herramientas nativas de Django.

### 9.1. Control de acceso

- La página de bienvenida es pública.
- El formulario de autenticación permite iniciar sesión.
- Las vistas CRUD requieren una sesión autenticada.
- El CRUD web utiliza `LoginRequiredMixin` y `PermissionRequiredMixin` para comprobar autenticación y permisos por modelo.
- Los ViewSets utilizan `PermisoPorGrupo` para comprobar los permisos correspondientes al método HTTP. En la implementación actual de la API, los superusuarios y el rol ADMIN tienen acceso directo.
- La interfaz utiliza las variables `puede_crear`, `puede_editar` y `puede_eliminar` para controlar los botones. Ocultar controles no sustituye la autorización del backend.
- El acceso web denegado a un usuario autenticado devuelve HTTP 403 y utiliza la plantilla personalizada cuando corresponde.
- El cierre de sesión se realiza mediante una solicitud POST.
- Los formularios web incorporan protección CSRF.
- Las contraseñas creadas mediante UsuarioForm utilizan el sistema de hash de Django.

Cuando un usuario intenta acceder al CRUD sin iniciar sesión, el sistema lo redirige al formulario de autenticación.

### 9.2. Grupos y permisos

Los grupos y permisos se administran mediante Django Admin. La siguiente matriz corresponde a las pruebas del recurso Conductores; los demás módulos dependen de los permisos asignados a cada cuenta.

| Operación | Administrador de prueba | Operador | Consultor |
|---|---|---|---|
| Consultar (`view`) | Sí | Sí | Sí |
| Crear (`add`) | Sí | Sí | No |
| Modificar (`change`) | Sí | Sí | No |
| Eliminar (`delete`) | Sí | No | No |

El consultor es una cuenta de prueba de solo lectura; no implica la creación de un nuevo valor en el campo de rol del modelo Usuario.

### 9.3. Integridad de los registros

Las vistas de eliminación gestionan los errores asociados a relaciones protegidas mediante ProtectedError.

También se impide que un administrador elimine su propia cuenta mediante el CRUD web.

Las operaciones de eliminación presentan una pantalla de confirmación antes de ejecutar la acción.

### 9.4. Protección de credenciales

Las credenciales de conexión a la base de datos y la configuración sensible de Django se administran mediante variables de entorno.

La librería python-decouple permite obtener estas variables desde el archivo .env.

El archivo .env no forma parte de la versión actual del repositorio y se entrega mediante la plataforma de evaluación.

Las credenciales de inicio de sesión no se muestran en las plantillas HTML.

El proyecto está configurado para un entorno académico de desarrollo local. Para una implementación en producción se deben generar nuevas credenciales, revisar los permisos y desactivar el modo DEBUG.

---

## 10. API REST

La API REST desarrollada durante las evaluaciones anteriores se mantiene integrada en el proyecto.

Se utilizan serializers, ModelViewSet y DefaultRouter para exponer los recursos correspondientes.

URL principal:

```text
http://127.0.0.1:8000/transporte/
```

### 10.1. Endpoints disponibles

| Recurso | Endpoint |
|---|---|
| Usuarios | /transporte/usuarios/ |
| Conductores | /transporte/conductores/ |
| Vehículos | /transporte/vehiculos/ |
| Rutas | /transporte/rutas/ |
| Viajes | /transporte/viajes/ |
| Historial de viajes | /transporte/historial-viajes/ |
| Incidencias | /transporte/incidencias/ |

### 10.2. Métodos HTTP

| Método | Acción |
|---|---|
| GET | Consultar registros. |
| POST | Crear registros. |
| PUT | Actualizar completamente un registro. |
| PATCH | Actualizar parcialmente un registro. |
| DELETE | Eliminar un registro. |

### 10.3. Ejemplo de creación de una ruta

Solicitud:

```text
POST /transporte/rutas/
```

Contenido JSON:

```json
{
    "nombre": "Temuco-Santiago",
    "origen": "Temuco",
    "destino": "Santiago",
    "distancia_km": "680.50",
    "duracion_estimada_min": 480,
    "publica": true,
    "activa": true
}
```

La solicitud debe realizarse con una cuenta autorizada y utilizar datos que no generen conflictos con los registros existentes.

---

### 10.4. Documentación OpenAPI

La documentación se genera mediante drf-spectacular. Swagger permite consultar los endpoints y ejecutar solicitudes de prueba con una cuenta autorizada. ReDoc presenta la descripción de los recursos, parámetros y esquemas de la API.

ReDoc: http://127.0.0.1:8000/api/redoc/

Swagger: http://127.0.0.1:8000/api/swagger/

Esquema OpenAPI: http://127.0.0.1:8000/api/schema/

Se utilizó drf-spectacular con drf-spectacular-sidecar como alternativa a drf-yasg. La documentación no reemplaza las comprobaciones de permisos del servidor.

---

## 11. Orden recomendado para crear registros

Debido a las relaciones entre las entidades, se recomienda crear los registros en el siguiente orden:

1. Usuarios.
2. Conductores.
3. Vehículos.
4. Rutas.
5. Viajes.
6. Historial de viajes.
7. Incidencias.

Este orden facilita la asignación de las relaciones necesarias para registrar viajes y sus acontecimientos asociados.

---

## 12. Estructura del repositorio

```text
Evaluacion-1-BACKEND/
│
├── motor_django/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── transporte/
│   ├── management/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   │   ├── admin/
│   │   ├── rest_framework/
│   │   ├── crud/
│   │   │   ├── base.html
│   │   │   ├── lista.html
│   │   │   ├── detalle.html
│   │   │   ├── formulario.html
│   │   │   ├── confirmar_eliminar.html
│   │   │   └── login.html
│   │   ├── bienvenida.html
│   │   ├── 403.html
│   │   └── 404.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── sql/
│   └── bdgestion.sql
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
├── Manual_vistas.pdf
├── manualdevistaseva4.pdf
└── readme.md
```

El archivo .env y el entorno virtual GestionTransporte se mantienen localmente y no forman parte del repositorio.

---

## 13. Pruebas de funcionamiento

Se realizaron pruebas manuales mediante el navegador y los registros del servidor de desarrollo de Django.

Las evidencias documentan:

- Página pública de bienvenida.
- Inicio de sesión.
- Navegación entre pantallas.
- ListView de las siete entidades.
- CreateView de vehículos.
- DetailView de vehículos.
- UpdateView de vehículos.
- DeleteView de vehículos.
- Funcionamiento de la API REST.
- Cierre de sesión.
- Redirección ante accesos sin autenticación.

### 13.1. Prueba del ciclo CRUD

Para comprobar el funcionamiento del CRUD se utilizó un vehículo ficticio con patente TEST26, marca Toyota y modelo Coaster.

Inicialmente, el vehículo fue registrado con una capacidad de 30 pasajeros.

Posteriormente, se consultó su información individual y se modificó la capacidad a 40 pasajeros.

Finalmente, se realizó su eliminación mediante la pantalla de confirmación.

Las operaciones fueron verificadas mediante las interfaces web y los registros HTTP del servidor.

### 13.2. Códigos HTTP observados

| Código | Descripción |
|---|---|
| 200 | Solicitud procesada correctamente. |
| 201 | Registro creado mediante la API. |
| 204 | Registro eliminado correctamente mediante la API. |
| 302 | Redirección después de una operación o autenticación. |
| 403 | Acceso denegado por permisos. |
| 404 | Recurso no encontrado. |

### 13.3. Pruebas de autorización mediante Swagger

Las pruebas manuales se realizaron sobre `/transporte/conductores/` y sus rutas de detalle.

| Método | Administrador | Operador | Consultor |
|---|---|---|---|
| GET | 200 | 200 | 200 |
| POST | 201 | 201 | 403 |
| PUT | 200 | 200 | 403 |
| PATCH | 200 | 200 | 403 |
| DELETE | 204 | 403 | 403 |

Después de eliminar un registro con la cuenta administradora, se realizó una consulta individual que devolvió 404. También se comprobó la visibilidad de los botones del CRUD con las tres cuentas de prueba.

---

## 14. Evidencias de la evaluación

El manual actualizado reúne las evidencias del navegador, el servidor de desarrollo, la administración de grupos y permisos, los accesos autorizados y denegados, Swagger y ReDoc. El manual de la evaluación 4 contiene 36 páginas y 54 figuras de evidencia.

Las imágenes se encuentran acompañadas de explicaciones sobre las funcionalidades implementadas, las solicitudes HTTP y los resultados obtenidos.

- [Manual de vistas - Evaluación 3](./Manual_vistas.pdf)
- [Manual de vistas y evidencias - Evaluación 4](./manualdevistaseva4.pdf)

---

## 15. Archivos de entrega

| Elemento | Ubicación |
|---|---|
| Código fuente | Repositorio de GitHub. |
| README | Repositorio de GitHub. |
| Script SQL original | sql/bdgestion.sql |
| Script SQL para la evaluación | bdgestion.pdf, plataforma de evaluación. |
| Variables de entorno | .env.pdf, plataforma de evaluación. |
| Plantilla de variables de entorno | .env.example, repositorio. |
| Manual de vistas - Evaluación 3 | Manual_vistas.pdf, repositorio. |
| Manual de vistas - Evaluación 4 | manualdevistaseva4.pdf, repositorio y plataforma de evaluación. |

Los archivos bdgestion.pdf y .env.pdf entregados mediante la plataforma conservan su contenido original. Únicamente se modifica o agrega la extensión .pdf según las instrucciones de entrega.

---

## 16. Conclusión

El desarrollo del sistema de gestión de transporte permitió complementar la API REST existente mediante interfaces web funcionales y operaciones CRUD implementadas con herramientas nativas de Django.

La incorporación de formularios personalizados, vistas basadas en clases, mecanismos de autenticación y navegación permite centralizar la administración de las entidades que componen el sistema.

La aplicación conserva las funcionalidades de las evaluaciones anteriores y proporciona una interfaz que facilita la gestión de los registros almacenados en MySQL.

La separación de las variables de entorno y el código fuente permite mantener una configuración independiente para cada instalación del proyecto. La actualización incorpora control de acceso por permisos, una interfaz adaptada a cada cuenta y documentación interactiva de la API.

---

## Autor

**Estudiante:** Sebastián Parra
**Asignatura:** Programación Backend
**Docente:** Erick Bailey Rebolledo
**Evaluación:** N.° 4 - Autenticación, autorización y documentación API.
**Fecha:** 11 de diciembre de 2026.
