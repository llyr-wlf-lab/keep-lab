def ok(u):
    if u.admin:
        log(u)
        return True
    return False
