
from django.urls import path, include
from rest_framework import routers
from transporte import views


# ==========================================
# API REST - EVALUACION ANTERIOR
# ==========================================

enrutador = routers.DefaultRouter()

enrutador.register(r'usuarios', views.UsuarioViewSet)
enrutador.register(r'conductores', views.ConductorViewSet)
enrutador.register(r'vehiculos', views.VehiculoViewSet)
enrutador.register(r'rutas', views.RutaViewSet)
enrutador.register(r'viajes', views.ViajeViewSet)
enrutador.register(r'historial-viajes', views.HistorialEstadoViajeViewSet)
enrutador.register(r'incidencias', views.IncidenciaViewSet)


urlpatterns = [

    # ==========================================
    # CRUD USUARIOS
    # ==========================================

    path('gestion/usuarios/',
         views.UsuarioListView.as_view(),
         name='usuario_lista'),

    path('gestion/usuarios/crear/',
         views.UsuarioCreateView.as_view(),
         name='usuario_crear'),

    path('gestion/usuarios/<int:pk>/',
         views.UsuarioDetailView.as_view(),
         name='usuario_detalle'),

    path('gestion/usuarios/<int:pk>/editar/',
         views.UsuarioUpdateView.as_view(),
         name='usuario_editar'),

    path('gestion/usuarios/<int:pk>/eliminar/',
         views.UsuarioDeleteView.as_view(),
         name='usuario_eliminar'),


    # ==========================================
    # CRUD CONDUCTORES
    # ==========================================

    path('gestion/conductores/',
         views.ConductorListView.as_view(),
         name='conductor_lista'),

    path('gestion/conductores/crear/',
         views.ConductorCreateView.as_view(),
         name='conductor_crear'),

    path('gestion/conductores/<int:pk>/',
         views.ConductorDetailView.as_view(),
         name='conductor_detalle'),

    path('gestion/conductores/<int:pk>/editar/',
         views.ConductorUpdateView.as_view(),
         name='conductor_editar'),

    path('gestion/conductores/<int:pk>/eliminar/',
         views.ConductorDeleteView.as_view(),
         name='conductor_eliminar'),


    # ==========================================
    # CRUD VEHICULOS
    # ==========================================

    path('gestion/vehiculos/',
         views.VehiculoListView.as_view(),
         name='vehiculo_lista'),

    path('gestion/vehiculos/crear/',
         views.VehiculoCreateView.as_view(),
         name='vehiculo_crear'),

    path('gestion/vehiculos/<int:pk>/',
         views.VehiculoDetailView.as_view(),
         name='vehiculo_detalle'),

    path('gestion/vehiculos/<int:pk>/editar/',
         views.VehiculoUpdateView.as_view(),
         name='vehiculo_editar'),

    path('gestion/vehiculos/<int:pk>/eliminar/',
         views.VehiculoDeleteView.as_view(),
         name='vehiculo_eliminar'),


    # ==========================================
    # CRUD RUTAS
    # ==========================================

    path('gestion/rutas/',
         views.RutaListView.as_view(),
         name='ruta_lista'),

    path('gestion/rutas/crear/',
         views.RutaCreateView.as_view(),
         name='ruta_crear'),

    path('gestion/rutas/<int:pk>/',
         views.RutaDetailView.as_view(),
         name='ruta_detalle'),

    path('gestion/rutas/<int:pk>/editar/',
         views.RutaUpdateView.as_view(),
         name='ruta_editar'),

    path('gestion/rutas/<int:pk>/eliminar/',
         views.RutaDeleteView.as_view(),
         name='ruta_eliminar'),


    # ==========================================
    # CRUD VIAJES
    # ==========================================

    path('gestion/viajes/',
         views.ViajeListView.as_view(),
         name='viaje_lista'),

    path('gestion/viajes/crear/',
         views.ViajeCreateView.as_view(),
         name='viaje_crear'),

    path('gestion/viajes/<int:pk>/',
         views.ViajeDetailView.as_view(),
         name='viaje_detalle'),

    path('gestion/viajes/<int:pk>/editar/',
         views.ViajeUpdateView.as_view(),
         name='viaje_editar'),

    path('gestion/viajes/<int:pk>/eliminar/',
         views.ViajeDeleteView.as_view(),
         name='viaje_eliminar'),


    # ==========================================
    # CRUD HISTORIAL
    # ==========================================

    path('gestion/historial/',
         views.HistorialListView.as_view(),
         name='historial_lista'),

    path('gestion/historial/crear/',
         views.HistorialCreateView.as_view(),
         name='historial_crear'),

    path('gestion/historial/<int:pk>/',
         views.HistorialDetailView.as_view(),
         name='historial_detalle'),

    path('gestion/historial/<int:pk>/editar/',
         views.HistorialUpdateView.as_view(),
         name='historial_editar'),

    path('gestion/historial/<int:pk>/eliminar/',
         views.HistorialDeleteView.as_view(),
         name='historial_eliminar'),


    # ==========================================
    # CRUD INCIDENCIAS
    # ==========================================

    path('gestion/incidencias/',
         views.IncidenciaListView.as_view(),
         name='incidencia_lista'),

    path('gestion/incidencias/crear/',
         views.IncidenciaCreateView.as_view(),
         name='incidencia_crear'),

    path('gestion/incidencias/<int:pk>/',
         views.IncidenciaDetailView.as_view(),
         name='incidencia_detalle'),

    path('gestion/incidencias/<int:pk>/editar/',
         views.IncidenciaUpdateView.as_view(),
         name='incidencia_editar'),

    path('gestion/incidencias/<int:pk>/eliminar/',
         views.IncidenciaDeleteView.as_view(),
         name='incidencia_eliminar'),


    # ==========================================
    # RUTAS API REST
    # ==========================================

    path('', include(enrutador.urls)),
]
