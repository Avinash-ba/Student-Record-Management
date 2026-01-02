def user_groups(request):
    if request.user.is_authenticated:
        return {
            'is_admin': request.user.groups.filter(name='Admin').exists(),
            'is_teacher': request.user.groups.filter(name='Teacher').exists(),
        }
    return {}
