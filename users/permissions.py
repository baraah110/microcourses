# core/users/permissions.py
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsSelfOrReadOnly(BasePermission):
    """
    يسمح للمستخدم أن يطلع على بيانات غيره (قراءة فقط)،
    لكن يمنع التعديل إلا على بياناته الشخصية.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        # obj يمكن أن يكون User أو Profile
        target_user = getattr(obj, "user", obj)  # Profile.user أو User نفسه
        return request.user.is_authenticated and request.user == target_user