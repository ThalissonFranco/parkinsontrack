from rest_framework.routers import DefaultRouter

from .views import ProfissionalViewSet, PacienteViewSet, AvaliacaoViewSet

router = DefaultRouter()
router.register('profissionais', ProfissionalViewSet, basename='profissional')
router.register('pacientes', PacienteViewSet, basename='paciente')
router.register('avaliacoes', AvaliacaoViewSet, basename='avaliacao')

urlpatterns = router.urls