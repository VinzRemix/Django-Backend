from django.contrib.auth.mixins import AccessMixin, LoginRequiredMixin
from django.http import JsonResponse

from .functions import auth



# class LoginRequiredApiMixin(AccessMixin):
class LoginRequiredApiMixin():
    def dispatch(self, request, *args, **kwargs):
        if not auth(request):
            return JsonResponse({"success": False, "message": "Please login"}, status=401)

        return super().dispatch(request, *args, **kwargs)