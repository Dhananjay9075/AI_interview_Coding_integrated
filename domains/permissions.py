from rest_framework import permissions

class DomainAdminOnlyPermission(permissions.BasePermission):
    """
    Allow access only to authenticated users whose role == "admin"
    (case‑insensitive) OR who are Django superusers.
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS: # Read-only for all authenticated users
            return request.user.is_authenticated
        
        return (
            request.user.is_authenticated
            and (
                request.user.is_superuser or
                getattr(request.user, "role", "").lower() == "admin"
            )
        )

