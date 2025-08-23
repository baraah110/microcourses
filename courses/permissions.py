from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsInstructorOrReadOnly(BasePermission):

    """only instructors can update courses , anybody else can read only"""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user == obj.instructor


class IsAdminOrInstructor(BasePermission):

    """only admin or instructor can create or update Categories"""

    def has_permission(self, request, view):
        return(
            request.user and request.user.is_authenticated and (
                request.user.is_staff or getattr(request.user, "role", None)=="instructor"
            )
        )