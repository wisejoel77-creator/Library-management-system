def admin_required(func):

    def wrapper(*args, **kwargs):

        manager = args[0]

        if manager.current_user.role != "admin":
            print("Admin access only")
            return

        return func(*args, **kwargs)

    return wrapper