from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models.deletion import ProtectedError

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from rest_framework import viewsets
from rest_framework.permissions import BasePermission

from . import models, serializers, forms


# ==========================================
# PAGINA DE BIENVENIDA
# ==========================================

def bienvenida(request):
    return render(request, 'bienvenida.html')


# ==========================================
# PERMISOS DE ADMINISTRADOR
# ==========================================

class PermisoAdministrador(BasePermission):

    def has_permission(self, request, view):
        usuario = request.user

        return bool(
            usuario.is_authenticated and (
                usuario.is_superuser or
                usuario.rol == models.Usuario.Rol.ADMIN
            )
        )

class PermisoPorGrupo(BasePermission):

    def has_permission(self, request, view):
        usuario = request.user

        if not usuario.is_authenticated:
            return False

        if usuario.is_superuser or usuario.rol == models.Usuario.Rol.ADMIN:
            return True

        modelo = view.queryset.model
        app = modelo._meta.app_label
        nombre = modelo._meta.model_name

        permisos = {
            'GET': 'view',
            'HEAD': 'view',
            'OPTIONS': 'view',
            'POST': 'add',
            'PUT': 'change',
            'PATCH': 'change',
            'DELETE': 'delete',
        }

        accion = permisos.get(request.method)

        if accion is None:
            return False

        return usuario.has_perm(f'{app}.{accion}_{nombre}')
    
class ViewSetProtegido(viewsets.ModelViewSet):
    permission_classes = [PermisoPorGrupo]


# ==========================================
# API REST - EVALUACION ANTERIOR
# ==========================================

class UsuarioViewSet(ViewSetProtegido):
    queryset = models.Usuario.objects.all()
    serializer_class = serializers.UsuarioSerializer


class ConductorViewSet(ViewSetProtegido):
    queryset = models.Conductor.objects.all()
    serializer_class = serializers.ConductorSerializer


class VehiculoViewSet(ViewSetProtegido):
    queryset = models.Vehiculo.objects.all()
    serializer_class = serializers.VehiculoSerializer


class RutaViewSet(ViewSetProtegido):
    queryset = models.Ruta.objects.all()
    serializer_class = serializers.RutaSerializer


class ViajeViewSet(ViewSetProtegido):
    queryset = models.Viaje.objects.all()
    serializer_class = serializers.ViajeSerializer


class HistorialEstadoViajeViewSet(ViewSetProtegido):
    queryset = models.HistorialEstadoViaje.objects.all()
    serializer_class = serializers.HistorialEstadoViajeSerializer


class IncidenciaViewSet(ViewSetProtegido):
    queryset = models.Incidencia.objects.all()
    serializer_class = serializers.IncidenciaSerializer


# ==========================================
# CONFIGURACION GENERAL DEL CRUD WEB
# ==========================================

class CRUDMixin(LoginRequiredMixin, PermissionRequiredMixin):
    login_url = '/login/'
    entidad = ''
    titulo = ''
    campos_lista = []

    permiso_accion = 'view'

    def get_permission_required(self):
        meta = self.model._meta
        return (f'{meta.app_label}.{self.permiso_accion}_{meta.model_name}',)

    def get_success_url(self):
        return reverse(f'{self.entidad}_lista')

    def obtener_campos(self, objeto):

        datos = []

        for nombre in self.campos_lista:

            campo = self.model._meta.get_field(nombre)
            valor = getattr(objeto, nombre)

            metodo = getattr(
                objeto,
                f'get_{nombre}_display',
                None
            )

            if callable(metodo):
                valor = metodo()

            if isinstance(valor, bool):
                valor = 'Sí' if valor else 'No'

            if valor is None:
                valor = '-'

            datos.append({
                'nombre': campo.verbose_name,
                'valor': valor,
            })

        return datos

    def get_context_data(self, **kwargs):

        contexto = super().get_context_data(**kwargs)

        contexto['titulo'] = self.titulo
        contexto['entidad'] = self.entidad

        meta = self.model._meta
        usuario = self.request.user

        contexto['puede_crear'] = usuario.has_perm(
            f'{meta.app_label}.add_{meta.model_name}'
        )

        contexto['puede_editar'] = usuario.has_perm(
            f'{meta.app_label}.change_{meta.model_name}'
        )

        contexto['puede_eliminar'] = usuario.has_perm(
            f'{meta.app_label}.delete_{meta.model_name}'
        )

        contexto['url_lista'] = reverse(
            f'{self.entidad}_lista'
        )

        contexto['url_crear'] = reverse(
            f'{self.entidad}_crear'
        )

        if getattr(self, 'object', None):

            contexto['url_detalle'] = reverse(
                f'{self.entidad}_detalle',
                args=[self.object.pk]
            )

            contexto['url_editar'] = reverse(
                f'{self.entidad}_editar',
                args=[self.object.pk]
            )

            contexto['url_eliminar'] = reverse(
                f'{self.entidad}_eliminar',
                args=[self.object.pk]
            )

            contexto['campos'] = self.obtener_campos(
                self.object
            )

        return contexto


# ==========================================
# VISTAS BASE
# ==========================================

class ListaBase(CRUDMixin, ListView):

    permiso_accion = 'view'

    template_name = 'crud/lista.html'
    context_object_name = 'registros'
    ordering = ['pk']

    def get_context_data(self, **kwargs):

        contexto = super().get_context_data(**kwargs)

        contexto['columnas'] = [
            self.model._meta.get_field(campo).verbose_name
            for campo in self.campos_lista
        ]

        contexto['filas'] = []

        for objeto in contexto['registros']:

            contexto['filas'].append({

                'objeto': objeto,

                'campos': self.obtener_campos(objeto),

                'detalle': reverse(
                    f'{self.entidad}_detalle',
                    args=[objeto.pk]
                ),

                'editar': reverse(
                    f'{self.entidad}_editar',
                    args=[objeto.pk]
                ),

                'eliminar': reverse(
                    f'{self.entidad}_eliminar',
                    args=[objeto.pk]
                ),

            })

        return contexto


class DetalleBase(CRUDMixin, DetailView):

    permiso_accion = 'view'

    template_name = 'crud/detalle.html'
    context_object_name = 'registro'


class CrearBase(CRUDMixin, CreateView):

    permiso_accion = 'add'

    template_name = 'crud/formulario.html'

    def get_context_data(self, **kwargs):

        contexto = super().get_context_data(**kwargs)
        contexto['accion'] = 'Crear'

        return contexto

    def form_valid(self, form):

        respuesta = super().form_valid(form)

        messages.success(
            self.request,
            'Registro creado correctamente.'
        )

        return respuesta


class EditarBase(CRUDMixin, UpdateView):

    permiso_accion = 'change'

    template_name = 'crud/formulario.html'

    def get_context_data(self, **kwargs):

        contexto = super().get_context_data(**kwargs)
        contexto['accion'] = 'Modificar'

        return contexto

    def form_valid(self, form):

        respuesta = super().form_valid(form)

        messages.success(
            self.request,
            'Registro actualizado correctamente.'
        )

        return respuesta


class EliminarBase(CRUDMixin, DeleteView):

    permiso_accion = 'delete'

    template_name = 'crud/confirmar_eliminar.html'

    def form_valid(self, form):

        if self.model == models.Usuario:

            if self.object.pk == self.request.user.pk:

                messages.error(
                    self.request,
                    'No puedes eliminar tu propio usuario.'
                )

                return redirect(self.get_success_url())

        try:

            respuesta = super().form_valid(form)

            messages.success(
                self.request,
                'Registro eliminado correctamente.'
            )

            return respuesta

        except ProtectedError:

            messages.error(
                self.request,
                'No se puede eliminar el registro porque '
                'tiene otros registros asociados.'
            )

            return redirect(self.get_success_url())


# ==========================================
# CRUD USUARIOS
# ==========================================

class UsuarioConfig:

    model = models.Usuario
    entidad = 'usuario'
    titulo = 'Usuarios'

    campos_lista = [
        'username',
        'first_name',
        'last_name',
        'email',
        'telefono',
        'rol',
        'is_active',
    ]


class UsuarioListView(UsuarioConfig, ListaBase):
    pass


class UsuarioDetailView(UsuarioConfig, DetalleBase):
    pass


class UsuarioCreateView(UsuarioConfig, CrearBase):
    form_class = forms.UsuarioForm


class UsuarioUpdateView(UsuarioConfig, EditarBase):
    form_class = forms.UsuarioUpdateForm


class UsuarioDeleteView(UsuarioConfig, EliminarBase):
    pass


# ==========================================
# CRUD CONDUCTORES
# ==========================================

class ConductorConfig:

    model = models.Conductor
    entidad = 'conductor'
    titulo = 'Conductores'

    campos_lista = [
        'usuario',
        'nombre',
        'rut',
        'numero_licencia',
        'vencimiento_licencia',
        'activo',
    ]


class ConductorListView(ConductorConfig, ListaBase):
    pass


class ConductorDetailView(ConductorConfig, DetalleBase):
    pass


class ConductorCreateView(ConductorConfig, CrearBase):
    form_class = forms.ConductorForm


class ConductorUpdateView(ConductorConfig, EditarBase):
    form_class = forms.ConductorForm


class ConductorDeleteView(ConductorConfig, EliminarBase):
    pass


# ==========================================
# CRUD VEHICULOS
# ==========================================

class VehiculoConfig:

    model = models.Vehiculo
    entidad = 'vehiculo'
    titulo = 'Vehículos'

    campos_lista = [
        'patente',
        'marca',
        'modelo',
        'capacidad',
        'estado',
        'activo',
    ]


class VehiculoListView(VehiculoConfig, ListaBase):
    pass


class VehiculoDetailView(VehiculoConfig, DetalleBase):
    pass


class VehiculoCreateView(VehiculoConfig, CrearBase):
    form_class = forms.VehiculoForm


class VehiculoUpdateView(VehiculoConfig, EditarBase):
    form_class = forms.VehiculoForm


class VehiculoDeleteView(VehiculoConfig, EliminarBase):
    pass


# ==========================================
# CRUD RUTAS
# ==========================================

class RutaConfig:

    model = models.Ruta
    entidad = 'ruta'
    titulo = 'Rutas'

    campos_lista = [
        'nombre',
        'origen',
        'destino',
        'distancia_km',
        'duracion_estimada_min',
        'publica',
        'activa',
    ]


class RutaListView(RutaConfig, ListaBase):
    pass


class RutaDetailView(RutaConfig, DetalleBase):
    pass


class RutaCreateView(RutaConfig, CrearBase):
    form_class = forms.RutaForm


class RutaUpdateView(RutaConfig, EditarBase):
    form_class = forms.RutaForm


class RutaDeleteView(RutaConfig, EliminarBase):
    pass


# ==========================================
# CRUD VIAJES
# ==========================================

class ViajeConfig:

    model = models.Viaje
    entidad = 'viaje'
    titulo = 'Viajes'

    campos_lista = [
        'ruta',
        'vehiculo',
        'conductor',
        'creado_por',
        'fecha_salida',
        'fecha_llegada',
        'pasajeros',
        'estado',
    ]


class ViajeListView(ViajeConfig, ListaBase):
    pass


class ViajeDetailView(ViajeConfig, DetalleBase):
    pass


class ViajeCreateView(ViajeConfig, CrearBase):

    form_class = forms.ViajeForm

    def form_valid(self, form):

        form.instance.creado_por = self.request.user

        return super().form_valid(form)


class ViajeUpdateView(ViajeConfig, EditarBase):
    form_class = forms.ViajeForm


class ViajeDeleteView(ViajeConfig, EliminarBase):
    pass


# ==========================================
# CRUD HISTORIAL DE ESTADOS
# ==========================================

class HistorialConfig:

    model = models.HistorialEstadoViaje
    entidad = 'historial'
    titulo = 'Historial de viajes'

    campos_lista = [
        'viaje',
        'estado_anterior',
        'estado_nuevo',
        'usuario',
        'observacion',
        'fecha',
    ]


class HistorialListView(HistorialConfig, ListaBase):
    pass


class HistorialDetailView(HistorialConfig, DetalleBase):
    pass


class HistorialCreateView(HistorialConfig, CrearBase):

    form_class = forms.HistorialEstadoViajeForm

    def form_valid(self, form):

        form.instance.usuario = self.request.user

        return super().form_valid(form)


class HistorialUpdateView(HistorialConfig, EditarBase):
    form_class = forms.HistorialEstadoViajeForm


class HistorialDeleteView(HistorialConfig, EliminarBase):
    pass


# ==========================================
# CRUD INCIDENCIAS
# ==========================================

class IncidenciaConfig:

    model = models.Incidencia
    entidad = 'incidencia'
    titulo = 'Incidencias'

    campos_lista = [
        'viaje',
        'tipo',
        'descripcion',
        'resuelta',
        'fecha',
    ]


class IncidenciaListView(IncidenciaConfig, ListaBase):
    pass


class IncidenciaDetailView(IncidenciaConfig, DetalleBase):
    pass


class IncidenciaCreateView(IncidenciaConfig, CrearBase):
    form_class = forms.IncidenciaForm


class IncidenciaUpdateView(IncidenciaConfig, EditarBase):
    form_class = forms.IncidenciaForm


class IncidenciaDeleteView(IncidenciaConfig, EliminarBase):
    pass
