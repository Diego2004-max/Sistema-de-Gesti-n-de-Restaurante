from functools import wraps
from django.core.exceptions import PermissionDenied

def role_required(*roles):
    def deco(view):
        @wraps(view)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated or request.user.role not in roles and not request.user.is_superuser:
                raise PermissionDenied
            return view(request, *args, **kwargs)
        return _wrapped
    return deco
