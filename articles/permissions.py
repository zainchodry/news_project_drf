from rest_framework.permissions import BasePermission


class IsJournalistOrEditor(BasePermission):

    def has_permission(self, request, view):

        if request.method in ["POST", "PUT", "PATCH", "DELETE"]:
            return request.user.role in ["journalist", "editor", "admin"]

        return True