def can_view(user, record):
    return user is not None and user.get("id") == record.get("owner_id")


