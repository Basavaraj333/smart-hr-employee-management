from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from functools import wraps
def roles_required(*roles):
    def decorator(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            if request.user.is_superuser: return view(request, *args, **kwargs)
            profile = getattr(request.user, "profile", None)
            if not profile or profile.role not in roles: raise PermissionDenied
            return view(request, *args, **kwargs)
        return wrapped
    return decorator
