from rest_framework.permissions import BasePermission, IsAuthenticated


class IsDashboardMember(IsAuthenticated):
    """
    Mengizinkan akun staf, ketua, dan superuser masuk ke dashboard.
    Hak akses setiap fitur tetap diperiksa secara terpisah.
    """

    message = "Akses dashboard hanya untuk akun pengelola."

    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False

        return bool(request.user.is_staff or request.user.is_superuser)


class IsStaffMember(IsDashboardMember):
    """
    Alias kompatibilitas untuk penggunaan permission lama.
    """

    message = "Akses ditolak. Hanya akun pengelola yang dapat mengakses fitur ini."


class IsSuperuserMember(BasePermission):
    message = "Akses ditolak. Hanya superuser yang dapat mengelola akun dan grup."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_superuser
        )


class HasModelPermissions(IsAuthenticated):
    """
    Memeriksa izin Django berdasarkan model dan metode HTTP.
    Superuser otomatis memperoleh akses penuh.
    """

    message = "Akses ditolak. Akun Anda tidak memiliki izin untuk resource ini."

    permission_map = {
        "GET": "view",
        "HEAD": "view",
        "OPTIONS": "view",
        "POST": "add",
        "PUT": "change",
        "PATCH": "change",
        "DELETE": "delete",
    }

    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False

        user = request.user

        if user.is_superuser:
            return True

        model = getattr(view, "model", None)

        if model is None:
            queryset = getattr(view, "queryset", None)
            if queryset is not None:
                model = queryset.model

        if model is None and hasattr(view, "get_queryset"):
            try:
                model = view.get_queryset().model
            except Exception:
                return False

        action = self.permission_map.get(request.method)

        if model is None or action is None:
            return False

        permission = (
            f"{model._meta.app_label}."
            f"{action}_{model._meta.model_name}"
        )

        return user.has_perm(permission)
