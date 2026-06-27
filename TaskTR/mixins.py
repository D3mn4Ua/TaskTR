from django.core.exceptions import PermissionDenied
    
class UserIsOwnerMixin():
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.creator != self.request.user:
            raise PermissionDenied("You're not the owner of this task.")
        return super().dispatch(request, *args, **kwargs)