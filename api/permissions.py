from rest_framework import permissions


class OnlyStaffCanDelete(permissions.BasePermission):
    # my own permission: anyone who passes the other checks can read, add and change,
    # but only staff users (is_staff, like the admin) can delete
    message = "Only staff members can delete."

    def has_permission(self, request, view):
        if request.method == "DELETE":
            return request.user.is_staff
        return True
